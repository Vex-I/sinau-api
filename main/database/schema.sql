CREATE TABLE IF NOT EXISTS `logs` (
  `id` int(11) NOT NULL,
  `user_id` varchar(20) NOT NULL,
  `subject` varchar(20) NOT NULL,
  `start_stamp` datetime NOT NULL,
  `end_stamp` datetime 
);

CREATE TABLE IF NOT EXISTS `users` (
  `id` varchar(64) NOT NULL PRIMARY_KEY,
  `username` varchar(36) UNIQUE NOT NULL,
  `password` varchar(128) NOT NULL,
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS `tokens` (
  `id` int(11) NOT NULL,
  `token` varchar(32) NOT NULL,
  `role` varchar,
  `created_by` varchar(64),
  `expires_at` datetime, 
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP
);
