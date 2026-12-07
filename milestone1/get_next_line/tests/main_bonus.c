#include "../get_next_line_bonus.h"
#include <stdio.h>
#include <fcntl.h>
#include <unistd.h>

int	main(int argc, char **argv)
{
	int		fd;
	char	*res;

	if (argc == 1)
		fd = STDIN_FILENO;
	else
	{
		fd = open(argv[1], O_RDONLY);
		if (fd == -1)
			return (-1);
	}
	res = get_next_line(fd);
	printf("%s", res);
	while (res)
	{
		free(res);
		res = get_next_line(fd);
		printf("%s", res);
	}
	if (fd)
		close(fd);
	return (0);
}

