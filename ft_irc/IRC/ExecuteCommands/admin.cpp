/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   admin.cpp                                          :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mahautlatinis <mahautlatinis@student.42    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2023/10/06 18:26:38 by mahautlatin       #+#    #+#             */
/*   Updated: 2023/10/13 19:33:36 by mahautlatin      ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <IRC.hpp>
#include <fstream>

class	AdminInfo
{
	public: 
		std::string	name;
		std::string	location;
		std::string	email;

		AdminInfo(): 
			name(ADMIN_NAME),
			location(ADMIN_LOC),
			email(ADMIN_EMAIL)
		{
			return ;
		}

		virtual ~AdminInfo()
		{
			return ;
		}
};

static AdminInfo	administrator;

void	IRC::admin(Command const &cmd, 
			std::vector<t_clientCmd> &responseQueue)
{
	User	*user(cmd._user);

	std::string	resp(
		  getResponseFromCode(user, RPL_ADMINME, makeStringParams())
		+ getResponseFromCode(user, RPL_ADMINLOC1, makeStringParams(
				administrator.name
			))
		+ getResponseFromCode(user, RPL_ADMINLOC2, makeStringParams(
				administrator.location 
			))
		+ getResponseFromCode(user, RPL_ADMINEMAIL, makeStringParams(
				administrator.email 
			))
	);
	pushToQueue(user->_fd, resp, responseQueue);
	return ; 
}
