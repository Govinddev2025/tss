#install appache on amezon linux server in AWS with sample web page
sudo yum update -y
sudo yum install httpd -y
sudo systemctl start httpd
sudo systemctl enable httpd
echo "<h1>Server 1</h1>" | sudo tee /var/www/html/index.html
