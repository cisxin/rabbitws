import asyncio
from datetime import datetime
import aio_pika
import json

async def publish_message():
    connection = await aio_pika.connect_robust("amqp://admin:admin@10.23.0.111/")
    async with connection:
        channel = await connection.channel()
        exchange = await channel.get_exchange("amq.topic")  # Get reference to existing exchange

        while True:
            try:
                now = datetime.now()
                message_body = json.dumps({"price": now.strftime("%Y-%m-%d %H:%M:%S %f")})
                await exchange.publish(
                    aio_pika.Message(body=message_body.encode()),
                    routing_key="my_topic"  # 与客户端订阅的 routing key 对应
                )
                if now and now.microsecond % 10 == 1:
                    print(f"Publishing message at {now.strftime('%Y-%m-%d %H:%M:%S %f')}...")
                await asyncio.sleep(0.001)  # 等待1秒
            except KeyboardInterrupt:
                print("\nStopping message publication...")
                break

if __name__ == "__main__":
    asyncio.run(publish_message())

