# RAMS

<p align="center">
<img src="RAMS.jpg" alt="RAMS Overview" width="800">


## OS and software preparation

We base our experiment environment on Ubuntu 24.04 LTS and highly recommend that you do the same. This streamlines the setup process and avoids unexpected issues cause by incompatible software versions etc. Please make sure that you have Python installed. Also make sure that you have root or sudo permission.


## Install Nginx and FFmpeg

1. Update and install libs.

```shell
sudo apt update
sudo apt upgrade -y 

sudo apt install -y build-essential libpcre3 libpcre3-dev libssl-dev zlib1g zlib1g-dev unzip
```

2. Change the current directory and use sudo access.

```shell
cd /usr/local/src 
su 
```

3. Download nginx-rtmp module and all dependencies for nginx-1.27.4

```shell
wget https://nginx.org/download/nginx-1.27.4.tar.gz  
wget https://github.com/arut/nginx-rtmp-module/archive/master.zip
```

4. Unzip downloaded files

```shell
tar -zxvf nginx-1.27.4.tar.gz 
unzip master.zip
```

5. Compile nginx with rtmp module

```shell
cd nginx-1.27.4 

./configure --add-module=../nginx-rtmp-module-master --with-http_ssl_module 

make 
make install
```

6. Make directory for streaming

```shell
mkdir -p /usr/local/nginx/html/stream/hls
```

7. Modify nginx.conf

Find IP address of nginx server.

Use its IP address as the 'server_name' in the 'nginx.conf' file in 'nginx' folder.
Substitue that file for 'nginx.conf' in '/usr/local/nginx/conf' directory.

8. Install FFmpeg

We used ffmpeg version 6.1.1. and highly recommend that you do the same.

```shell
sudo apt update
sudo apt install ffmpeg
```

## Install RAMS/mediaServer


## Install RAMS/surveillanceServer


## Setting RAMS environment


## Running RAMS

For evaluation data and charts generation:

```powershell
cd evaluation
pip install pandas matplotlib
python test.py
```

Generated outputs:

- `evaluation/output/na-ra-abr-comparison-data.csv`
- `evaluation/output/na-ra-abr-summary.csv`
- `evaluation/output/na-ra-abr-load-comparison.png`
- `evaluation/output/na-ra-abr-delay-comparison.png`
- `evaluation/output/na-ra-abr-overall-average-load.png`
- `evaluation/output/na-ra-abr-overall-average-delay.png`


## Added Test Results

The following test artifacts are included in this project:

- test script: `evaluation/test.py`
- result folder: `evaluation/output/`
- generated csv files:
	- `evaluation/output/na-ra-abr-comparison-data.csv`
	- `evaluation/output/na-ra-abr-summary.csv`


## Contact
This page and files are still updating.

Jihoon Lim, Korea University, lim921211@korea.ac.kr

Goeun Park, Korea University, gopark@korea.ac.kr

