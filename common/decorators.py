import time
from common.logger import log


def log_api(func):
    """装饰器：统计接口请求信息 + 耗时"""
    def wrapper(self, *args, **kwargs):
        data = args[0] if len(args) > 0 else kwargs.get("data")
        url = args[1] if len(args) > 1 else kwargs.get("url")
        method = args[2] if len(args) > 2 else kwargs.get("method", "GET")

        full_url = self.handle_url(url)

        log.info("=" * 60)
        log.info(f"[请求] {method.upper()} {full_url}")
        log.info(f"[请求头] {dict(self.headers)}")
        log.info(f"[请求参数] {data}")

        start_time = time.time()
        result = func(self, *args, **kwargs)
        elapsed = (time.time() - start_time) * 1000  # 毫秒

        log.info(f"[响应结果] {result}")
        log.info(f"[耗时] {elapsed:.2f} ms")
        log.info("=" * 60)
        return result
    return wrapper
