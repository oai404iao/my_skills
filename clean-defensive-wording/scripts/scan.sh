#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 <docs|code|tests|all> <target-path>" >&2
  exit 2
fi

mode="$1"
target="$2"

run_rg() {
  local label="$1"
  shift
  echo "=== ${label} ==="
  rg "$@" "$target" || true
}

case "$mode" in
  docs|all)
    run_rg "中文高频防御词" -n '(不代表|不等于|不能据此|不保证|不承诺|不作为|不算|无异机|未演练|需重新核实|另行核实|按需核实|会变化|以.*为准|仅供|不自动)'
    run_rg "英文填充与免责套话" -ni '(it is (important|worth) (to note|noting|mentioning)|keep in mind|please note|depending on|may vary|tends to|generally speaking|as a general rule|use at your own risk|no guarantee|not guaranteed|does not (guarantee|imply|represent)|for reference only|subject to change)'
    run_rg "英文模糊情态词" -ni '\b(typically|generally|usually|potentially|possibly|presumably|may|might|could|carefully|ensure|important|note)\b'
    ;;
esac

case "$mode" in
  code|all)
    run_rg "宽泛异常捕获" -n '(except\s*(Exception|BaseException)?\s*:|catch\s*\([^)]*\)\s*\{)'
    run_rg "疑似推测性兜底默认值" -n '(\?\?|\|\|)\s*(\[\]|\{\}|""|'\'''\''|0|null|None|false|new Date|datetime\.now)'
    run_rg "内部冗余类型或空值守卫" -n '(isinstance|hasattr|typeof\s+\w+\s*===|!==\s*(undefined|null))'
    run_rg "过度设计抽象信号" -n '\b(Abstract\w*|Base\w*|\w*Factory|\w*Registry|\w*Strategy|\w*Provider|Protocol|ABC)\b'
    ;;
esac

case "$mode" in
  tests|all)
    run_rg "测试控制流与手写异常捕获" -n '^\s*(if\s*[\(: ]|else\b|for\s*[\( ]|while\s*[\( ]|switch\s*\(|try\s*[:{]|catch\s*\(|except\b)'
    run_rg "弱断言" -n '(toBeDefined|toBeTruthy|not\.toBeNull|assert\s+\w+\s+is\s+not\s+None|assertTrue\()'
    run_rg "过度 Mock 信号" -n '(MagicMock|monkeypatch|jest\.spyOn|jest\.mock|vi\.mock|Mockito\.when)'
    ;;
esac

if [[ "$mode" != "docs" && "$mode" != "code" && "$mode" != "tests" && "$mode" != "all" ]]; then
  echo "Unknown mode: $mode (expected docs|code|tests|all)" >&2
  exit 2
fi
