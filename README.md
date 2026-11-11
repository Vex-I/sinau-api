# sinau-api
A robust study session tracking API built using FastAPI, and a CLI built using
ncurses.

## Motivation
I'm always a bit obsessed about tracking my time allocation throughout the week.
Originally, I accomplished this with a combination of bash scripts, SQLite and
CRON jobs to track it. This progressed to me using a simple discord app to make
it easier. However, part of me wanted to make a system that could not only be
viewed by me, but also other people, live. 

The design is local-first, with an option to share certain time tracking with
others through basic REST API's, authenticated by tokens. I opted to use
tokens instead of JWT, since session would be quite long-lived.

## Usage

The main entry point is `sinau` which will open the CLI. You could either
download the release, or clone this repo and run the binary from there. Refer to
the man page for details (to be written.)
```
sinau [FLAGS] [COMMANDS]
```
You could pipe the program's output into something like an `i3status` setup,
which I personally do.

I also made certain considerations that makes it so that it can be used by
multiple people through the API.

```
┌───────────────┐   ┌────────────────┐   ┌─────────────────┐
│               ├──►│                │◄──┤                 │
│   local CLI   │   │  main system   │   │  external API   │
│               │◄──┤                ├──►│                 │
└───────────────┘   └─────┬──────────┘   └─────────────────┘
                          │   ▲                             
                          ▼   │                             
                    ┌─────────┴──────┐                      
                    │                │                      
                    │    database    │                      
                    │                │                      
                    └────────────────┘
```

The schema used for the db are as follows:
```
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

```

## Drawbacks
The use of `ncurses` as well as `FastAPI` makes this project quite heavier that
it could've been. Since I'm likely the only one that uses this, and would mostly
be using it locally, I don't really care :p.
