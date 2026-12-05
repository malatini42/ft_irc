"""Black-box protocol smoke tests for the 42 IRC server."""

import socket
import select
import os
import subprocess
import time
import unittest


ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ft_irc")


def _free_port():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


def _read_response(client, marker=None, timeout=0.8):
    client.setblocking(False)
    response = bytearray()
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        ready, _, _ = select.select([client], [], [], min(0.05, deadline - time.monotonic()))
        if not ready:
            if response:
                break
            continue
        chunk = client.recv(65536)
        if not chunk:
            break
        response.extend(chunk)
    client.settimeout(1)
    return response.decode("utf-8", errors="replace")


class IRCProtocolTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.port = _free_port()
        cls.server = subprocess.Popen(
            ["./ircserv", str(cls.port), "test-password"],
            cwd=ROOT,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
        )
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline:
            ready, _, _ = select.select([cls.server.stdout], [], [], 0.05)
            if ready and "IRC Server now active" in cls.server.stdout.readline():
                break
        else:
            cls.server.terminate()
            raise RuntimeError("IRC server did not start")

    @classmethod
    def tearDownClass(cls):
        cls.server.terminate()
        try:
            cls.server.wait(timeout=2)
        except subprocess.TimeoutExpired:
            cls.server.kill()
            cls.server.wait(timeout=2)

    def connect(self, nick="tester", register=True):
        client = socket.create_connection(("127.0.0.1", self.port), timeout=1)
        self.addCleanup(client.close)
        if register:
            client.sendall(
                ("PASS test-password\r\nNICK " + nick
                 + "\r\nUSER " + nick + " 0 * :Test User\r\n").encode()
            )
            self.registration_response = _read_response(client, " 1 " + nick + " ")
            self.assertIn(" 1 " + nick + " ", self.registration_response)
        return client

    def command(self, line, nick="tester", marker=None):
        client = self.connect(nick)
        client.sendall((line + "\r\n").encode())
        return _read_response(client, marker)

    def test_registration_sends_welcome(self):
        self.connect("welcome")
        self.assertIn(" 1 welcome ", self.registration_response)

    def test_registration_sends_motd_start(self):
        self.connect("welcome")
        self.assertIn(" 375 welcome ", self.registration_response)

    def test_registration_sends_motd_end(self):
        self.connect("welcome")
        self.assertIn(" 376 welcome ", self.registration_response)

    def test_ping_returns_pong(self):
        self.assertIn(" PONG ", self.command("PING :probe", "ping_user"))

    def test_missing_nick_reports_numeric_error(self):
        client = self.connect(register=False)
        client.sendall(b"NICK\r\n")
        self.assertIn(" 431 ", _read_response(client, " 431 "))

    def test_missing_user_parameters_reports_error(self):
        client = self.connect(register=False)
        client.sendall(b"USER only\r\n")
        self.assertIn(" 461 ", _read_response(client, " 461 "))

    def test_missing_join_channel_reports_error(self):
        self.assertIn(" 461 ", self.command("JOIN", "join_missing"))

    def test_names_empty_channel_list_ends(self):
        self.assertIn(" 366 ", self.command("NAMES", "names_empty"))

    def test_list_empty_channel_list_ends(self):
        self.assertIn(" 323 ", self.command("LIST", "list_empty"))

    def test_topic_unknown_channel_reports_error(self):
        self.assertIn(" 403 ", self.command("TOPIC #missing", "topic_missing"))

    def test_away_sets_status(self):
        self.assertIn(" 306 ", self.command("AWAY :gone", "away_set"))

    def test_away_without_message_clears_status(self):
        self.assertIn(" 305 ", self.command("AWAY", "away_clear"))

    def test_version_returns_implementation(self):
        self.assertIn(" 351 ", self.command("VERSION", "version_user"))

    def test_time_returns_server_time(self):
        self.assertIn(" 391 ", self.command("TIME", "time_user"))

    def test_admin_returns_server_information(self):
        self.assertIn(" 256 ", self.command("ADMIN", "admin_user"))

    def test_privmsg_without_recipient_reports_error(self):
        self.assertIn(" 411 ", self.command("PRIVMSG", "privmsg_empty"))

    def test_privmsg_without_text_reports_error(self):
        self.assertIn(" 412 ", self.command("PRIVMSG nobody", "privmsg_no_text"))

    def test_privmsg_unknown_nick_reports_error(self):
        self.assertIn(" 401 ", self.command("PRIVMSG nobody :hello", "privmsg_unknown"))

    def test_unknown_command_reports_error(self):
        self.assertIn(" 421 ", self.command("NOTACOMMAND", "unknown_user"))

    def test_join_creates_channel_and_lists_members(self):
        response = self.command("JOIN #join_test", "join_test", " 366 ")
        self.assertIn(" JOIN :#join_test", response)
        self.assertIn(" 353 ", response)
        self.assertIn(" 366 ", response)

    def test_topic_without_value_reports_empty_topic(self):
        client = self.connect("topic_empty")
        client.sendall(b"JOIN #topic_empty\r\n")
        _read_response(client, " 366 ")
        client.sendall(b"TOPIC #topic_empty\r\n")
        self.assertIn(" 331 ", _read_response(client, " 331 "))

    def test_channel_operator_can_set_topic(self):
        client = self.connect("topic_set")
        client.sendall(b"JOIN #topic_set\r\n")
        _read_response(client, " 366 ")
        client.sendall(b"TOPIC #topic_set :hello world\r\n")
        self.assertIn("TOPIC #topic_set :hello world", _read_response(client))

    def test_list_includes_joined_channel(self):
        client = self.connect("list_channel")
        client.sendall(b"JOIN #list_channel\r\n")
        _read_response(client, " 366 ")
        client.sendall(b"LIST #list_channel\r\n")
        self.assertIn(" 322 ", _read_response(client, " 322 "))

    def test_part_removes_user_from_channel(self):
        client = self.connect("part_channel")
        client.sendall(b"JOIN #part_channel\r\n")
        _read_response(client, " 366 ")
        client.sendall(b"PART #part_channel\r\n")
        self.assertIn(" PART :#part_channel", _read_response(client))

    def test_wrong_password_is_rejected(self):
        client = socket.create_connection(("127.0.0.1", self.port), timeout=1)
        self.addCleanup(client.close)
        client.sendall(b"PASS wrong\r\n")
        self.assertIn("Access denied by configuration", _read_response(client))

    def test_unregistered_disconnect_does_not_stop_server(self):
        idle = socket.create_connection(("127.0.0.1", self.port), timeout=1)
        idle.close()
        time.sleep(0.05)
        self.assertIn(" PONG ", self.command("PING :still_alive", "after_idle"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
