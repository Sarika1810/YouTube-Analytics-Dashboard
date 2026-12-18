-- Reset Python user password
ALTER USER 'yt_analytics'@'localhost'
IDENTIFIED BY 'YT_Project@2027';

-- Grant database permissions
GRANT SELECT, INSERT
ON youtube_analytics_2027.*
TO 'yt_analytics'@'localhost';

FLUSH PRIVILEGES;