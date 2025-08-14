docker stop rabbitmq0
docker rm rabbitmq0
docker run -dit -p 5672:5672 -p 15672:15672 -p 15674:15674 --name rabbitmq0 rabbitmq-web-stomp
