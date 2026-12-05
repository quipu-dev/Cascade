from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class InputSpec:
    """描述一个外部输入契约的元数据基类。"""
    name: str
    default: Any = None
    description: str = ""
    # NOTE: The 'required' attribute is removed; its logic is implicitly defined
    # by whether 'default' is present. A runtime error will occur if no default
    # is set and no value is provided.


@dataclass(frozen=True)
class ParamSpec(InputSpec):
    """描述一个命令行参数的元数据。"""
    type: Any = str  # 用于 CLI 类型转换


@dataclass(frozen=True)
class EnvSpec(InputSpec):
    """描述一个环境变量的元数据。"""
    pass
