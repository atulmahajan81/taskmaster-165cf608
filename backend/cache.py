import redis

class RedisCache:
    def __init__(self, host='localhost', port=6379, db=0):
        self.client = redis.StrictRedis(host=host, port=port, db=db)

    def get(self, key):
        return self.client.get(key)

    def set(self, key, value, ex=300):
        self.client.set(key, value, ex=ex)

    def delete(self, key):
        self.client.delete(key)

    def invalidate(self, pattern):
        keys = self.client.keys(pattern)
        if keys:
            self.client.delete(*keys)