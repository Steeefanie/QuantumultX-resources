# QuantumultX-resources

- `filter/`、`rewrite/`、`scripts/`、`icon/` 和根目录配置由外部客户端按路径引用。保留大小写与路径，改名需核对下游订阅和转换工具。
- 先区分 `sources/` 中的输入与工具生成的文件。调整生成规则时同步核查示例与许可证，禁止引入真实订阅、账号或设备信息。
- 从根目录运行 `python3 tools/build.py --check` 与 `python3 -m unittest discover -s tools -p "test_*.py"`。单独检查生成差异，目录整理不更新上游。
