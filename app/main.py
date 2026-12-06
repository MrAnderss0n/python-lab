import os
import pymysql
import redis


def check_redis() -> None:
    client = redis.Redis(
        host=os.environ["REDIS_HOST"],
        port=int(os.environ["REDIS_PORT"]),
        decode_responses=True,
    )
    client.set("service:status", "ok", ex=60)
    print("Redis ping:", client.ping(), "| value:", client.get("service:status"))


def check_mysql() -> None:
    conn = pymysql.connect(
        host=os.environ["MYSQL_HOST"],
        port=int(os.environ["MYSQL_PORT"]),
        user=os.environ["MYSQL_USER"],
        password=os.environ["MYSQL_PASSWORD"],
        database=os.environ["MYSQL_DATABASE"],
    )
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT VERSION();")
            version = cursor.fetchone()
            print("MySQL version:", version[0] if version else "unknown")
    finally:
        conn.close()


if __name__ == "__main__":
    check_redis()
    check_mysql()