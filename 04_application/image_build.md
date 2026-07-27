
Image Build Instructions
Build
bash
docker build -t myapp:latest .
Tag

docker tag myapp:latest localhost:5000/myapp:latest
Push

docker push localhost:5000/myapp:latest
Import to k3s

docker save myapp:latest -o myapp.tar
sudo k3s ctr image import myapp.tar
