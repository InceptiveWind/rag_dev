import time
import functools
import traceback
from typing import Optional, Dict

# 全局统计字典，存储所有用例的执行数据
TEST_STATS: Dict[str, Dict] = {}


def test_case_log(
        log_level: str = "INFO",
        show_return: bool = True,
        log_path: Optional[str] = None
) :
    # 考点4：带参数的装饰器需要多一层嵌套，外层接收装饰器参数，返回真正的装饰器
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 初始化当前用例的统计数据（首次调用时初始化）
            func_name = func.__qualname__  # 用__qualname__避免同名函数冲突（比如类方法和普通函数重名）
            if func_name not in TEST_STATS:
                TEST_STATS[func_name] = {
                    "call_count": 0,
                    "success_count": 0,
                    "fail_count": 0,
                    "total_time": 0.0
                }

            # 记录执行前信息
            start_time = time.time()
            call_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(start_time))
            module_name = func.__module__
            logs = []

            # 构造基础日志
            logs.append(f"[{log_level}] [{call_time}] 开始执行用例：{func_name}")
            if log_level == "DEBUG":
                logs.append(f"[DEBUG] 用例所在模块：{module_name}")
            logs.append(f"[{log_level}] 传入参数：位置参数={args}, 关键字参数={kwargs}")

            try:
                # 执行原函数
                result = func(*args, **kwargs)
                end_time = time.time()
                cost_time = (end_time - start_time) * 1000

                # 更新成功统计
                TEST_STATS[func_name]["call_count"] += 1
                TEST_STATS[func_name]["success_count"] += 1
                TEST_STATS[func_name]["total_time"] += cost_time

                # 构造成功日志
                logs.append(f"[{log_level}] 用例[{func_name}]执行成功")
                if show_return:
                    logs.append(f"[{log_level}] 返回结果：{result}")
                logs.append(f"[{log_level}] 执行耗时：{cost_time:.2f}ms\n")

                return result
            except Exception as e:
                end_time = time.time()
                cost_time = (end_time - start_time) * 1000

                # 更新失败统计
                TEST_STATS[func_name]["call_count"] += 1
                TEST_STATS[func_name]["fail_count"] += 1
                TEST_STATS[func_name]["total_time"] += cost_time

                # 构造错误日志
                logs.append(f"[ERROR] 用例[{func_name}]执行失败，异常类型：{type(e).__name__}")
                logs.append(f"[ERROR] 异常信息：{str(e)}")
                if log_level == "DEBUG":
                    logs.append(f"[ERROR] 堆栈信息：\n{traceback.format_exc()}")
                logs.append(f"[ERROR] 执行耗时：{cost_time:.2f}ms\n")
                raise
            finally:
                # 日志输出：控制台+文件
                log_content = "\n".join(logs)
                print(log_content)
                if log_path:
                    with open(log_path, "a", encoding="utf-8") as f:
                        f.write(log_content + "\n")

        return wrapper

    return decorator


# 导出统计数据的工具函数
def get_test_stats():
    return TEST_STATS.copy()


# 测试装饰器叠加：登录校验装饰器
def login_required(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("===== 模拟登录校验，已获取登录态 =====")
        return func(*args, **kwargs)

    return wrapper