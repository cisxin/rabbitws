FROM rabbitmq:3.13.7-management

ENV RABBITMQ_DEFAULT_USER=admin
ENV RABBITMQ_DEFAULT_PASS=admin

RUN rabbitmq-plugins enable --offline rabbitmq_web_stomp && rabbitmq-plugins enable --offline rabbitmq_web_stomp_examples

# 暴露端口
# 5672 - AMQP
# 15672 - 管理界面
# 15674 - Web STOMP
EXPOSE 5672 15672 15674

CMD ["rabbitmq-server"]
