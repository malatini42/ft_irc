INC_DIR := ./include

SRCS := ./main.cpp \
	./IRC/ManageUsers/ManageUsers.cpp \
	./IRC/ExecuteCommands/part.cpp \
	./IRC/ExecuteCommands/pass.cpp \
	./IRC/ExecuteCommands/who.cpp \
	./IRC/ExecuteCommands/time.cpp \
	./IRC/ExecuteCommands/die.cpp \
	./IRC/ExecuteCommands/kick.cpp \
	./IRC/ExecuteCommands/oper.cpp \
	./IRC/ExecuteCommands/kill.cpp \
	./IRC/ExecuteCommands/names.cpp \
	./IRC/ExecuteCommands/topic.cpp \
	./IRC/ExecuteCommands/privmsg.cpp \
	./IRC/ExecuteCommands/user.cpp \
	./IRC/ExecuteCommands/nick.cpp \
	./IRC/ExecuteCommands/list.cpp \
	./IRC/ExecuteCommands/ping.cpp \
	./IRC/ExecuteCommands/away.cpp \
	./IRC/ExecuteCommands/quit.cpp \
	./IRC/ExecuteCommands/notice.cpp \
	./IRC/ExecuteCommands/invite.cpp \
	./IRC/ExecuteCommands/join.cpp \
	./IRC/ExecuteCommands/mode.cpp \
	./IRC/ExecuteCommands/admin.cpp \
	./IRC/ExecuteCommands/motd.cpp \
	./IRC/ExecuteCommands/version.cpp \
	./IRC/ManageChannels/ManageChannels.cpp \
	./IRC/Command/Command.cpp \
	./IRC/Utils.cpp \
	./IRC/ManageCommands/NumericResponses.cpp \
	./IRC/ManageCommands/ManageCommands.cpp \
	./IRC/Channel/Channel.cpp \
	./IRC/User/Bot.cpp \
	./IRC/User/User.cpp \
	./IRC/IRC.cpp \
	./network/Client.cpp \
	./network/Server.cpp

OBJS := $(SRCS:.cpp=.o)
HEADERS := $(wildcard $(INC_DIR)/*.hpp)
NAME := ircserv

CXX ?= c++
CPPFLAGS += -I$(INC_DIR)
CXXFLAGS ?= -Wall -Wextra -Werror -std=c++98
LDFLAGS ?=
LDLIBS ?=
RM ?= rm -f

all: $(NAME)

$(NAME): $(OBJS)
	$(CXX) $(LDFLAGS) $(OBJS) $(LDLIBS) -o $@

%.o: %.cpp $(HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) -c $< -o $@

clean:
	$(RM) $(OBJS)

fclean: clean
	$(RM) $(NAME)

re: fclean all

test: all
	python3 ../tests/test_protocol.py

.PHONY: all clean fclean re test
