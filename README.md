# 💬 ft_irc — un serveur IRC en C++98

> Des clients se connectent en TCP, s’enregistrent, rejoignent des salons et échangent des messages selon le protocole IRC.

![Capture du projet ft_irc](./irc.png)

[🎥 Voir la démonstration](https://youtu.be/Qkiu0clasuQ) · [📘 Référence RFC 2812](https://www.rfc-editor.org/rfc/rfc2812)

## 🎯 Le défi

Ce projet d’équipe implémente un serveur IRC et plusieurs commandes de gestion des utilisateurs et des salons. Le code sépare notamment le transport réseau, les clients, les salons et le traitement des commandes. Le Makefile compile en **C++98**.

Pour découvrir le protocole, on peut d’abord se connecter en ligne de commande, puis comparer les échanges du serveur avec un client IRC ou Wireshark.

## 🧠 Notions travaillées

- sockets TCP, ports, acceptation de clients et échanges réseau;
- protocole textuel, parsing de commandes et réponses numériques;
- utilisateurs, salons, permissions et état partagé;
- conception orientée objet et compilation C++98;
- tests multi-clients et diagnostic de paquets.

## 🛠️ Compiler et essayer

```sh
cd ft_irc
make
./ircserv 6667 secret
```

Avec un client IRC, connectez-vous sur `127.0.0.1:6667` avec le mot de passe `secret`. Pour tester depuis un terminal, envoyez une séquence d’enregistrement (`PASS`, `NICK`, `USER`), puis essayez `JOIN #test` et `PRIVMSG #test :Bonjour`.

Le README d’origine décrit aussi des tests avec `telnet` et Wireshark (filtre `tcp.port == 6667`).

## 🧭 État et limites documentés

L’archive historique couvre les commandes listées dans le code, mais ses notes signalent des fonctionnalités partielles (notamment certaines variantes de `JOIN` et de protection par clé) ainsi que des cas de déconnexion à tester. Elle ne revendique pas une conformité complète à toute la RFC.

## 📅 Repère historique

Projet d’équipe du cursus 42; la date de validation n’est pas indiquée dans l’ancien README. Le premier commit public visible est daté du **2 janvier 2022**.
