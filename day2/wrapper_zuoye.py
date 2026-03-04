import time
import functools


def test_case_log(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        call_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(start_time))
        func_name = func.__name__
        print(f"[INFO] [{call_time}] 开始执行用例：{func_name}")
        print(f"[INFO] 传入参数：位置参数={args}, 关键字参数={kwargs}")
        try:
            result = func(*args, **kwargs)
            end_time = time.time()
            cost_time = (end_time - start_time) * 1000
            print(f"[INFO] 用例[{func_name}]执行成功，返回结果：{result}")
            print(f"[INFO] 用例[{func_name}]执行耗时：{cost_time:.2f}ms\n")
            return result
        except Exception as e:
            end_time = time.time()
            cost_time = (end_time - start_time) * 1000
            print(f"[ERROR] 用例[{func_name}]执行失败，异常信息：{type(e).__name__}: {str(e)}")
            print(f"[ERROR] 用例[{func_name}]执行耗时：{cost_time:.2f}ms\n")
            raise

    return wrapper


@test_case_log
def test_add(a, b):
    """测试加法函数"""
    time.sleep(0.1)  # 模拟接口请求耗时
    return a + b
test_add(1, 2)
