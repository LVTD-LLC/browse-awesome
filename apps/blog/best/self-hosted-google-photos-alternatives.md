---
title: "Best self-hosted Google Photos alternatives (2026): Immich, Ente, PhotoPrism and more"
seo_title: Best Self-Hosted Google Photos Alternatives (2026)
description: >-
  The self-hosted photo apps that can replace Google Photos, compared on what actually decides
  the switch: how your phone backs up, whether the app can use the photo folders you already
  have, where face recognition runs, how to bring a Google Takeout across, the hardware each one
  asks for and when its code last changed on GitHub.
meta_description: Immich, Ente, PhotoPrism, LibrePhotos, Nextcloud Memories, Photoview and PiGallery2 compared on phone backup, existing folders, face recognition, Takeout import and hardware. Refreshed monthly.
edition: December 2026
published_at: 2026-12-21T01:15:00+03:00
updated_at: 2026-12-21T01:15:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Best of
  - Self-hosted
tags:
  - Self-hosted
  - Photos
  - Homelab
  - Privacy
keywords:
  - self hosted google photos alternative
  - google photos alternative self hosted
  - self hosted google photos
  - self hosted photo management
  - self hosted photo backup
  - immich vs photoprism
  - immich alternative
  - open source google photos alternative
featured_repositories:
  - immich-app/immich
  - ente/ente
  - photoprism/photoprism
  - LibrePhotos/librephotos
  - pulsejet/memories
  - photoview/photoview
  - bpatrik/pigallery2
faq:
  - question: What is the best self-hosted Google Photos alternative?
    answer: >-
      Immich, if you want the closest match to Google Photos: official iOS and Android apps with
      background backup, face recognition, a map, memories and shared albums, all running on your
      own server. It asks for more hardware than the others (6 GB of RAM minimum, 8 GB
      recommended). Pick Ente instead if you want end-to-end encryption, and PhotoPrism if you
      mainly want to browse and search a folder of photos you already have.
  - question: Immich vs PhotoPrism, which should I choose?
    answer: >-
      Choose Immich if phone backup matters most: it has official mobile apps that upload in the
      background, and PhotoPrism doesn't. PhotoPrism is a web app (installable as a PWA) built
      around indexing an existing originals folder, and its docs point to third-party apps such as
      PhotoSync or WebDAV for getting photos off a phone. Immich can also read existing folders
      through external libraries, but edits you make there stay in Immich's database rather than
      in the files.
  - question: Can I import my Google Takeout into Immich?
    answer: >-
      Yes, but not with Immich itself. Immich's docs recommend immich-go, a community tool that
      reads the JSON files Takeout puts next to each photo so dates, albums and locations survive.
      Its README says it is compatible with Immich v2 and v3; Immich v4 came out on December 18,
      2026, so check immich-go's issue tracker before a large import into a v4 server. Ente's
      desktop app and Nextcloud Memories have their own Takeout importers.
  - question: Which self-hosted photo app is end-to-end encrypted?
    answer: >-
      Ente, out of the apps here. Files are encrypted on your phone or computer before they are
      uploaded, so the server stores data it can't read. That is also why face recognition and
      search run on your devices rather than on the server, and why Ente can't index a folder of
      photos that is already sitting on the server's disk.
  - question: Can I run a Google Photos alternative on a Raspberry Pi?
    answer: >-
      Yes, but pick the app for the hardware. PiGallery2 says it is built for low-resource servers
      like the Raspberry Pi, and Ente's server needs 1 GB of RAM because the heavy work happens on
      your devices. Immich asks for at least 6 GB of RAM (4 GB works with machine learning turned
      off) and PhotoPrism for 2 cores, 3 GB of RAM and 4 GB of swap.
  - question: Do I still need a backup if I self-host my photos?
    answer: >-
      Yes. A self-hosted photo app is one copy of your library, not a backup of it. Immich's README
      opens with a warning to follow a 3-2-1 backup plan, and the same applies to every app here.
      Back up both the photo files and the app's database, because albums, names of people and
      other edits often live only in the database.
---

**Short answer:** install [Immich](#immich-the-closest-thing-to-google-photos) if you want Google Photos on your own server: phone backup in the background, faces, search and shared albums. Choose [Ente](#ente-end-to-end-encrypted-photos) if you want the server not to be able to see your photos at all. If your photos already live in folders and you mainly want to browse them, look at [PhotoPrism](#photoprism-index-the-folders-you-already-have), [Photoview](#photoview-folders-become-albums) or [PiGallery2](#pigallery2-a-read-only-gallery-for-small-servers). Already run Nextcloud? Add [Memories](#nextcloud-memories-photos-inside-nextcloud).

Most "Google Photos alternative" lists rank apps by features or stars. The switch usually succeeds or fails on four plainer questions: how photos get off your phone, whether the app works with the folders you already have, how your Google Takeout gets in with its dates intact, and whether your server is big enough. This guide answers those four for each app, plus where face recognition runs and when the code last changed.

We read each project's README and documentation and checked its repository through the GitHub API on December 20, 2026. Commit counts cover November 20 to December 20, 2026, on the default branch. Every app here is in [Awesome Selfhosted](/lists/awesome-selfhosted/), which links to 1,139 repositories; Browse Awesome indexes 1,095 of them, and 12 of those are archived. Most also appear in [Awesome Homelab](/lists/awesome-homelab/). We didn't install or benchmark the apps, so there are no speed claims here.

## What changed in this edition

- **First edition (December 2026).** We refresh this page monthly at this URL. From the next update, this section lists new entries, apps that dropped out and the biggest changes.
- **Immich v4.0.0 came out on December 18, 2026.** It needs a v3 or v4 mobile app (v2 apps no longer connect), adds passkeys and a public beta of FUTO Backups, a paid off-site backup service that the release notes say is free until mid-to-late January. Moving the database to PostgreSQL 19 is recommended but optional for now. Read the [v4 migration guide](https://immich.app/blog/v4-migration) before upgrading.

**Quick picks by job**

- **Closest to Google Photos:** [Immich](#immich-the-closest-thing-to-google-photos)
- **End-to-end encrypted:** [Ente](#ente-end-to-end-encrypted-photos)
- **Browse and search an existing photo folder:** [PhotoPrism](#photoprism-index-the-folders-you-already-have)
- **Runs without Docker on Windows or a Mac:** [LibrePhotos](#librephotos-face-recognition-without-docker)
- **You already run Nextcloud:** [Nextcloud Memories](#nextcloud-memories-photos-inside-nextcloud)
- **Folders as albums, simple sharing:** [Photoview](#photoview-folders-become-albums)
- **Raspberry Pi or another small server:** [PiGallery2](#pigallery2-a-read-only-gallery-for-small-servers)

## Comparison table

| App | Phone backup | Uses your existing folders | Face recognition | Google Takeout import | Minimum hardware (from docs) | License |
| --- | --- | --- | --- | --- | --- | --- |
| Immich | Official iOS and Android apps, background upload | Yes, as read-only external libraries | Yes, on your server | Through immich-go (community tool) | 6 GB RAM, 2 cores | AGPL-3.0 |
| Ente | Official iOS and Android apps, background upload | No, files are encrypted by a client first | Yes, on your phone or computer | Built into the desktop app | Server: 1 GB RAM, 1 core | AGPL-3.0 |
| PhotoPrism | No official app: PWA, PhotoSync or WebDAV | Yes, it indexes an originals folder | Yes, on your server | Reads Google Photos metadata | 3 GB RAM, 2 cores, 4 GB swap | AGPL-3.0 |
| LibrePhotos | Official app not released yet | Yes, it scans existing folders | Yes, on your server | Not documented | 4 GB RAM, 2 cores | MIT |
| Nextcloud Memories | Nextcloud's own apps do the uploading | Yes, your Nextcloud files | Through separate Nextcloud apps | Built in | Whatever Nextcloud needs | AGPL-3.0 |
| Photoview | No phone app documented | Yes, directories become albums | Yes, on your server | Not documented | Not stated | AGPL-3.0 |
| PiGallery2 | No phone app; optional web upload, off by default | Yes, mounted read-only | Shows face tags already in your files | Not documented | Built for a Raspberry Pi | MIT |

| App | Last commit (Dec 20) | Commits in 30 days | Latest release |
| --- | --- | --- | --- |
| Immich | Dec 20, 2026 | 283 | v4.0.0, Dec 18, 2026 |
| Ente | Dec 19, 2026 | 736 (whole monorepo) | Released per app |
| PhotoPrism | Dec 19, 2026 | 745 | Build 261029, Oct 29, 2026 |
| LibrePhotos | Dec 20, 2026 | 426 (whole monorepo) | 1.9.0, Dec 17, 2026 |
| Nextcloud Memories | Dec 18, 2026 | 44 | v11.1.5, Dec 16, 2026 |
| Photoview | Dec 19, 2026 | 6 | v2.4.0, Jun 23, 2024 |
| PiGallery2 | Dec 20, 2026 | 283 | 3.8.0, Nov 18, 2026 |

"Uses your existing folders" asks whether the app can show photos that are already on the server without you uploading them again. "Not documented" means we didn't find it in the project's README or docs, not that it is impossible. Ente's and LibrePhotos' commit counts cover monorepos that also hold other apps or the docs, so they overstate activity on photo features alone.

## Full Google Photos replacements

### Immich: the closest thing to Google Photos

**Runs on:** Docker Compose on Linux (Windows and macOS through Docker Desktop are possible but discouraged) · **Repo:** [immich-app/immich](https://github.com/immich-app/immich)

Immich has the feature list people expect from Google Photos: a timeline, official iOS and Android apps that back up selected albums when the app opens and periodically in the background, face recognition and clustering, search by metadata, objects, faces and CLIP (search by description), a map, "x years ago" memories, shared albums and partner sharing, Live Photos and RAW support. Machine learning runs in its own container on your server, so photos don't leave it for indexing. Mobile backup only uses Wi-Fi by default, and the app skips files the server already has, based on a checksum of each file.

**Worth knowing:** it is the heaviest app here. The docs ask for 6 GB of RAM and 2 cores at minimum (8 GB and 4 cores recommended); 4 GB works only with machine learning turned off. The PostgreSQL database should be on a local SSD, never a network share, and thumbnails and transcoded videos add 10 to 20% to your library's size. External libraries let Immich show a folder that already exists, but albums and descriptions you add there are stored only in Immich, and moving a file inside the library loses them on the next scan. For a Google Takeout, Immich's docs point to the community tool [immich-go](https://github.com/simulot/immich-go); its README says it supports Immich v2 and v3, and its last commit was October 25, 2026, so check its issues before importing into v4.

### Ente: end-to-end encrypted photos

**Runs on:** Docker Compose; a quickstart script starts the server, database and object storage · **Repo:** [ente/ente](https://github.com/ente/ente)

Ente Photos is the open-source app behind Ente's paid cloud service, and the same server code can be self-hosted for free: you pay only for your own server and storage. Its distinguishing feature is end-to-end encryption. Your phone or computer encrypts each file before upload, so whoever runs the server can't see your photos. The official apps can be pointed at your own server, back up in the background and share albums privately, including collaborative albums.

**Worth knowing:** encryption changes how everything else works. Face recognition and natural-language search run on your phone or desktop, not on the server, and they don't work in the web app. The server can't index photos already on its disk, so existing photos go in through a client: the desktop app can import a Google Takeout (ZIP files or an unzipped folder, matching each photo to its JSON metadata) and can "watch" folders on your computer to upload new files. The upside is a light server: 1 GB of RAM and 1 CPU core per the docs. The codebase has been audited by Cure53, Symbolic Software and Fallible, according to its README.

### LibrePhotos: face recognition without Docker

**Runs on:** a Windows installer, a Mac app for Apple silicon, a single Docker container, Docker Compose, Kubernetes or Unraid · **Repo:** [LibrePhotos/librephotos](https://github.com/LibrePhotos/librephotos)

LibrePhotos scans your existing photo folders and adds face detection and clustering, object detection, generated captions, semantic search, places on a map and albums generated from events. It is the only app here with an official installer for Windows and a Mac app for Apple silicon, so you can try it without learning Docker. It supports RAW, HEIC and JPEG XL, videos and Live Photos, multiple users and public links.

**Worth knowing:** the official mobile app isn't released yet. Its README says there is no build on Google Play, the App Store, F-Droid or TestFlight, so today phone photos have to reach the server some other way. Plan for 4 GB of RAM and 2 cores at minimum; the README strongly recommends 8 GB or more for the machine learning features. Version 1.9.0 came out on December 17, 2026, and the project recently merged five repositories into one.

## Galleries for the photos you already have

### PhotoPrism: index the folders you already have

**Runs on:** Docker Compose on Linux, Mac or Windows, plus FreeBSD, Raspberry Pi and NAS devices · **Repo:** [photoprism/photoprism](https://github.com/photoprism/photoprism)

PhotoPrism indexes an originals folder and leaves your files where they are. It labels photos automatically by content and location, recognizes faces, plays Live Photos and has search filters that combine labels, location, resolution, color and quality. It extracts and merges metadata from Exif, XMP and other sources such as Google Photos, which helps with a Takeout. Over WebDAV, Windows Explorer and macOS Finder can open, add and delete files in the library as if it were a local folder.

**Worth knowing:** there is no official native phone app. PhotoPrism is a progressive web app you can install on a home screen, and its docs suggest third-party apps such as PhotoSync for background phone backup. Some features, including interactive world maps, are reserved for paying members; the code is AGPL-3.0, although GitHub doesn't detect the license automatically. The docs ask for 2 cores, 3 GB of RAM and 4 GB of swap, and recommend MariaDB over SQLite for large libraries.

### Nextcloud Memories: photos inside Nextcloud

**Runs on:** an existing Nextcloud server, installed from the Nextcloud app store · **Repo:** [pulsejet/memories](https://github.com/pulsejet/memories)

Memories turns the photos in your Nextcloud files into a timeline with albums, a map, metadata editing in bulk, video transcoding and sharing with people outside your instance. It can migrate from Nextcloud Photos and Google Takeout, and its README says it has been tested on instances with over a million photos. An Android app is on Google Play and F-Droid.

**Worth knowing:** for automatic phone uploads, Memories' README points to the official Nextcloud apps for iOS and Android, and face and object tagging come from two separate Nextcloud apps, [Recognize](https://github.com/nextcloud/recognize) or [Face Recognition](https://github.com/matiasdelellis/facerecognition). After installing, you run `php occ memories:index` to index existing photos. It makes most sense if you already run Nextcloud; installing Nextcloud only for photos means maintaining a much bigger system.

### Photoview: folders become albums

**Runs on:** Docker, Debian 12 and 13, Ubuntu · **Repo:** [photoview/photoview](https://github.com/photoview/photoview)

Photoview shows the photos on your server's filesystem and maps each directory to an album, so you keep organizing and backing up with ordinary file tools. Each user gets a path on the filesystem, albums and single photos can be shared with an optional password, faces are detected and grouped, and RAW files and videos are supported. It supports SQLite, MariaDB (the default choice in its README) and PostgreSQL 17 or 18.

**Worth knowing:** its README documents no phone app or upload, so photos reach the server's folders some other way. The last tagged release, v2.4.0, is from June 23, 2024, and the repository had 6 commits in the 30 days we checked. Its README advises securing it before exposing it to the internet, because basic logins alone aren't enough to protect private photos.

### PiGallery2: a read-only gallery for small servers

**Runs on:** Docker (`amd64` and `arm64v8` images); native installs are possible but unsupported · **Repo:** [bpatrik/pigallery2](https://github.com/bpatrik/pigallery2)

PiGallery2 points at a photo folder, shows the directory structure as it is and never modifies your photos: the Docker example mounts the folder read-only. Search supports boolean logic, saved searches act as albums, folders and search results can be shared with password-protected links, and a photo-frame mode loops through a folder or a search, for example photos of John from the last seven days of every past year. It is built for low-resource servers like the Raspberry Pi.

**Worth knowing:** it doesn't detect faces itself. It reads face regions that another photo tool already wrote into your files' XMP metadata (Adobe's XMP face region format). Uploads are off by default and only add new files. It doesn't rate-limit requests, so put a reverse proxy in front of it before you expose it to the internet. Version 3.8.0 came out on November 18, 2026.

## How we chose these apps

We started from the photo apps in [Awesome Selfhosted](/lists/awesome-selfhosted/) and [Awesome Homelab](/lists/awesome-homelab/) and kept those that can stand in for at least part of Google Photos: storing a personal library, browsing it on a timeline or by folder, and finding people and places. For each one we read the README and the installation, backup and import documentation, and checked on GitHub on December 20, 2026: last commit, commits since November 20, latest release, license and whether the repository is archived. None of the seven is archived.

We left out [Lychee](https://github.com/LycheeOrg/Lychee) and [Piwigo](https://github.com/Piwigo/Piwigo), which focus on publishing and sharing galleries on a website, and [Pixelfed](https://github.com/pixelfed/pixelfed), a federated photo-sharing network. Star counts aren't shown: they say more about a project's age and launch than about whether it suits your server today.

Whatever you choose, keep a copy of the original files and a backup of the app's database somewhere else. To explore more options, [browse every repository in Awesome Selfhosted](/repos/?list=awesome-selfhosted) or open an app's page on Browse Awesome to see which other lists include it.
