# Go 小技巧索引

> 本文件由 `scripts/build_index.py` 从仓库 README.md 自动生成，请勿手工编辑。
> 修改内容请改 README 进度表，然后重新运行脚本。

## 汇总

- 已发布篇数：44
- 已占用编号：1 – 120（共 120 条）
- **下一篇可用编号：121**
- README 声明的 Total：120

## 按编号查

| 编号 | 知识点 | 篇号 | 目录 | 难度 |
| --- | --- | --- | --- | --- |
| 1 | 函数返回值屏蔽 | 第一篇 | code_01 | ⭐ |
| 2 | context继承特性 | 第一篇 | code_01 | ⭐ |
| 3 | 禁止main函数退出 | 第一篇 | code_01 | ⭐ |
| 4 | map值的遍历次序函数 | 第一篇 | code_01 | ⭐ |
| 5 | fallthrough关键字 | 第二篇 | code_02 | ⭐⭐⭐ |
| 6 | 简式变量声明仅能在函数内部使用 | 第二篇 | code_02 | ⭐⭐⭐ |
| 7 | 防止main函数提前退出 | 第二篇 | code_02 | ⭐⭐⭐ |
| 8 | 包循环依赖错误fallthrough | 第二篇 | code_02 | ⭐⭐⭐ |
| 9 | Go项目中对依赖库版本的升级与降级 | 第三篇 | code_03 | ⭐ |
| 10 | goroutine异常 | 第三篇 | code_03 | ⭐ |
| 11 | Go中slice作为参数是值传递 | 第三篇 | code_03 | ⭐ |
| 12 | Go omitempty关键字 | 第四篇 | code_04 | ⭐ |
| 13 | JSON Marshal需要注意的问题 | 第四篇 | code_04 | ⭐ |
| 14 | Go iota关键字 | 第四篇 | code_04 | ⭐ |
| 15 | goroutine控制并发数量的方式 | 第五篇 | code_05 | ⭐⭐ |
| 16 | Go发起HTTP请求 | 第五篇 | code_05 | ⭐⭐ |
| 17 | 断言 | 第五篇 | code_05 | ⭐⭐ |
| 18 | pprof查看运行时状态信息 | 第六篇 | code_06 | ⭐⭐⭐ |
| 19 | goruntine使用后的销毁 | 第六篇 | code_06 | ⭐⭐⭐ |
| 20 | Go日志输出到文件 | 第七篇 | code_07 | ⭐⭐ |
| 21 | recover方式的异常处理 | 第七篇 | code_07 | ⭐⭐ |
| 22 | Go HTTP请求重定向 | 第七篇 | code_07 | ⭐⭐ |
| 23 | 优雅的关闭Go程序 | 第八篇 | code_08 | ⭐⭐ |
| 24 | 指针声明后未赋值前不能直接操作 | 第八篇 | code_08 | ⭐⭐ |
| 25 | channel方式代替time.Sleep | 第八篇 | code_08 | ⭐⭐ |
| 26 | 遍历指针数组 [该问题在Go1.22版本已修复] | 第九篇 | code_09 | ⭐ |
| 27 | 检查nil以提升程序安全性和健壮性 | 第九篇 | code_09 | ⭐ |
| 28 | Go string的长度 | 第十篇 | code_10 | ⭐ |
| 29 | Go优雅的Test方法 | 第十篇 | code_10 | ⭐ |
| 30 | slice的各种截取 | 第十篇 | code_10 | ⭐ |
| 31 | Go函数式编程 | 第十一篇 | code_11 | ⭐⭐ |
| 32 | 不建议map使用指针类型作为Key | 第十一篇 | code_11 | ⭐⭐ |
| 33 | 直接使用值为nil的slice和map | 第十一篇 | code_11 | ⭐⭐ |
| 34 | Go库函数和Protobuf函数在JSON序列化Message类型结构体上的不同 | 第十二篇 | code_12 | ⭐ |
| 35 | Go HTTP全局异常处理器 | 第十二篇 | code_12 | ⭐ |
| 36 | Go HTTP文件上传下载 | 第十三篇 | code_13 | ⭐ |
| 37 | Go程序弹出浏览器 | 第十三篇 | code_13 | ⭐ |
| 38 | init()函数的执行机制 | 第十四篇 | code_14 | ⭐⭐⭐ |
| 39 | sync.Once同步原语 | 第十四篇 | code_14 | ⭐⭐⭐ |
| 40 | Go进行保留小数的运算 | 第十四篇 | code_14 | ⭐⭐⭐ |
| 41 | Go程序跟踪函数的执行时间 | 第十五篇 | code_15 | ⭐⭐ |
| 42 | Go链式编程 | 第十五篇 | code_15 | ⭐⭐ |
| 43 | 结构体值接收者和指针接收者实现接口的区别 | 第十五篇 | code_15 | ⭐⭐ |
| 44 | 切片的长度和容量 | 第十六篇 | code_16 | ⭐ |
| 45 | for循环中使用defer | 第十六篇 | code_16 | ⭐ |
| 46 | Go语言TrimLeft函数 | 第十六篇 | code_16 | ⭐ |
| 47 | Go定时任务 | 第十七篇 | code_17 | ⭐⭐ |
| 48 | Cgo简单使用 | 第十七篇 | code_17 | ⭐⭐ |
| 49 | 使用下划线增加数字可读性 | 第十八篇 | code_18 | ⭐ |
| 50 | 格式化方法中多次使用相同参数 | 第十八篇 | code_18 | ⭐ |
| 51 | 数组的模糊计数 | 第十八篇 | code_18 | ⭐ |
| 52 | goto语法和label的使用 | 第十九篇 | code_19 | ⭐⭐⭐ |
| 53 | 使用slice和map的内置函数 | 第二十篇 | code_20 | ⭐⭐ |
| 54 | 避免不必要的类型转换 | 第二十篇 | code_20 | ⭐⭐ |
| 55 | 优雅的字符串拼接方式 | 第二十篇 | code_20 | ⭐⭐ |
| 56 | errors.Is方法与==两种方式进行error比较 | 第二十一篇 | code_21 | ⭐⭐ |
| 57 | 带缓冲channel和无缓冲channel区别 | 第二十一篇 | code_21 | ⭐⭐ |
| 58 | defer func() 函数返回值 | 第二十一篇 | code_21 | ⭐⭐ |
| 59 | Go有符号类型和无符号类型 | 第二十二篇 | code_22 | ⭐ |
| 60 | Go数组和切片 | 第二十二篇 | code_22 | ⭐ |
| 61 | Go结构体类型比较 | 第二十二篇 | code_22 | ⭐ |
| 62 | Go Module控制Go版本 | 第二十三篇 | code_23 | ⭐⭐ |
| 63 | int转string注意事项 | 第二十三篇 | code_23 | ⭐⭐ |
| 64 | Go项目查看mod依赖关系 | 第二十三篇 | code_23 | ⭐⭐ |
| 65 | go interface{}类型校验 | 第二十四篇 | code_24 | ⭐ |
| 66 | go mod tidy验签失败 | 第二十四篇 | code_24 | ⭐ |
| 67 | 使用atomic包实现无锁并发控制 | 第二十五篇 | code_25 | ⭐⭐ |
| 68 | Gin框架的中间件机制 | 第二十五篇 | code_25 | ⭐⭐ |
| 69 | 搞懂nil切片和空切片 | 第二十五篇 | code_25 | ⭐⭐ |
| 70 | string转[]byte是否会发生内存拷贝 | 第二十六篇 | code_26 | ⭐ |
| 71 | Go程序获取文件的哈希值 | 第二十六篇 | code_26 | ⭐ |
| 72 | Go语言中的Scan函数 | 第二十七篇 | code_27 | ⭐⭐⭐ |
| 73 | debug.Stack()打印堆栈信息 | 第二十七篇 | code_27 | ⭐⭐⭐ |
| 74 | Go条件编译 | 第二十七篇 | code_27 | ⭐⭐⭐ |
| 75 | runtime.Caller(1)获取调用者信息 | 第二十八篇 | code_28 | ⭐⭐⭐ |
| 76 | for循环 + select{}语法 | 第二十八篇 | code_28 | ⭐⭐⭐ |
| 77 | 可变类型比较 | 第二十九篇 | code_29 | ⭐⭐ |
| 78 | Slice 最大值与最小值 | 第二十九篇 | code_29 | ⭐⭐ |
| 79 | Map 转换为 Slice | 第二十九篇 | code_29 | ⭐⭐ |
| 80 | Map 合并 | 第二十九篇 | code_29 | ⭐⭐ |
| 81 | 切片共享底层数组 | 第三十篇 | code_30 | ⭐⭐⭐ |
| 82 | 获取Go函数的注释 | 第三十篇 | code_30 | ⭐⭐⭐ |
| 83 | Go struct内存对齐 | 第三十一篇 | code_31 | ⭐⭐⭐ |
| 84 | 使用空结构体(struct{})节省内存 | 第三十一篇 | code_31 | ⭐⭐⭐ |
| 85 | sync.Map的原理和使用方式 | 第三十二篇 | code_32 | ⭐⭐⭐ |
| 86 | 实现有序的Map | 第三十二篇 | code_32 | ⭐⭐⭐ |
| 87 | Validator自定义校验规则 | 第三十三篇 | code_33 | ⭐⭐⭐ |
| 88 | sync.Pool优化对象复用 | 第三十三篇 | code_33 | ⭐⭐⭐ |
| 89 | sync.WaitGroup的正确使用 | 第三十三篇 | code_33 | ⭐⭐⭐ |
| 90 | nil的语义陷阱 | 第三十三篇 | code_33 | ⭐⭐⭐ |
| 91 | sync.Mutex锁复制导致的异常 | 第三十四篇 | code_34 | ⭐⭐⭐ |
| 92 | Go堆栈机制下容易导致的并发问题 | 第三十四篇 | code_34 | ⭐⭐⭐ |
| 93 | 循环依赖导致栈溢出 | 第三十五篇 | code_35 | ⭐⭐⭐ |
| 94 | 无法捕获子协程的panic | 第三十五篇 | code_35 | ⭐⭐⭐ |
| 95 | 使用gops获取正在运行的Go进程 | 第三十六篇 | code_36 | ⭐⭐ |
| 96 | 将静态文件编译到Go程序中 | 第三十六篇 | code_36 | ⭐⭐ |
| 97 | Go语言通过多重赋值实现变量值交换 | 第三十六篇 | code_36 | ⭐⭐ |
| 98 | Go结构体非导出字段不会被序列化 | 第三十七篇 | code_37 | ⭐⭐ |
| 99 | Go语言的字符串是不可变 | 第三十七篇 | code_37 | ⭐⭐ |
| 100 | 代码块{}的作用范围 | 第三十七篇 | code_37 | ⭐⭐ |
| 101 | new和make的区别 | 第三十八篇 | code_38 | ⭐⭐ |
| 102 | Go语言的string和byte | 第三十八篇 | code_38 | ⭐⭐ |
| 103 | context的超时控制是如何实现的？ | 第三十九篇 | code_39 | ⭐⭐⭐ |
| 104 | slice不是并发安全的 | 第三十九篇 | code_39 | ⭐⭐⭐ |
| 105 | Go语言中的CAS | 第三十九篇 | code_39 | ⭐⭐⭐ |
| 106 | 子协程panic的后果与解决方案 | 第四十篇 | code_40 | ⭐⭐ |
| 107 | Go语言中map解决哈希冲突的机制 | 第四十篇 | code_40 | ⭐⭐ |
| 108 | Go语言的空值 | 第四十一篇 | code_41 | ⭐⭐⭐ |
| 109 | flag包使用过程中需要注意的问题 | 第四十一篇 | code_41 | ⭐⭐⭐ |
| 110 | Go语言进行sha256加密 | 第四十二篇 | code_42 | ⭐⭐⭐ |
| 111 | JSON解析时int溢出问题 | 第四十二篇 | code_42 | ⭐⭐⭐ |
| 112 | time.After的内存泄漏 | 第四十二篇 | code_42 | ⭐⭐⭐ |
| 113 | select和for循环的死锁问题 | 第四十三篇 | code_43 | ⭐⭐⭐ |
| 114 | defer改变函数返回值 | 第四十三篇 | code_43 | ⭐⭐⭐ |
| 115 | 如何优雅地停止 goroutine | 第四十三篇 | code_43 | ⭐⭐⭐ |
| 116 | 死锁问题：写入缓冲区满了，读取方无法读取 | 第四十四篇 | code_44 | ⭐⭐⭐ |
| 117 | 错误地不关闭 Channel，导致接收方无法判断何时停止 | 第四十四篇 | code_44 | ⭐⭐⭐ |
| 118 | 错误地在接收端关闭 Channel，导致 panic | 第四十四篇 | code_44 | ⭐⭐⭐ |
| 119 | 读取已关闭的 Channel 时处理不当 | 第四十四篇 | code_44 | ⭐⭐⭐ |
| 120 | 向已关闭的 Channel 写入数据导致 panic | 第四十四篇 | code_44 | ⭐⭐⭐ |

## 按篇查

### 第一篇（编号 1–4）

- 代码目录：`code_01`
- 关键词：context、map
- 难度：⭐
- 原文：https://mp.weixin.qq.com/s/2suBNq6RFN1INarY5pTkpA

  - 1. 函数返回值屏蔽
  - 2. context继承特性
  - 3. 禁止main函数退出
  - 4. map值的遍历次序函数

### 第二篇（编号 5–8）

- 代码目录：`code_02`
- 关键词：变量声明、函数、包依赖
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247485221&idx=1&sn=35ba81fd1b3d7d029e071c2f40cfb083&chksm=97a3cac8a0d443dee4cf3615017f1ff970ad4a620db0d8a8393bc2df6c228e7361995d72fea4#rd

  - 5. fallthrough关键字
  - 6. 简式变量声明仅能在函数内部使用
  - 7. 防止main函数提前退出
  - 8. 包循环依赖错误fallthrough

### 第三篇（编号 9–11）

- 代码目录：`code_03`
- 关键词：goroutine、slice
- 难度：⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247485371&idx=1&sn=c0d43c4d50cb3fd198c1617742beeaa1&chksm=97a3ca56a0d44340e46742b2378e5c6ebcb32ce2edc0b8266a7356f92989c6cd2d5418e38db4#rd

  - 9. Go项目中对依赖库版本的升级与降级
  - 10. goroutine异常
  - 11. Go中slice作为参数是值传递

### 第四篇（编号 12–14）

- 代码目录：`code_04`
- 关键词：omitempty、json、iota
- 难度：⭐
- 原文：https://mp.weixin.qq.com/s/8irznbZxQ1tiDCyzsJJDUQ

  - 12. Go omitempty关键字
  - 13. JSON Marshal需要注意的问题
  - 14. Go iota关键字

### 第五篇（编号 15–17）

- 代码目录：`code_05`
- 关键词：goroutine、HTTP、断言
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247485391&idx=1&sn=034608e1cc1351436ff22cb0b5ebc45b&chksm=97a3ca22a0d44334b2b1f82ea81411ff1335b352f7ad35f8179ff3f0a7cf17b2175af007b67f#rd

  - 15. goroutine控制并发数量的方式
  - 16. Go发起HTTP请求
  - 17. 断言

### 第六篇（编号 18–19）

- 代码目录：`code_06`
- 关键词：pprof、goruntine
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247485413&idx=1&sn=c6520ac6911c598f86877c4155185f35&chksm=97a3ca08a0d4431e4d1c0135cc9ee951213222c155847794338f74d5126a6278ac1659f716eb#rd

  - 18. pprof查看运行时状态信息
  - 19. goruntine使用后的销毁

### 第七篇（编号 20–22）

- 代码目录：`code_07`
- 关键词：日志、HTTP、异常处理
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247485446&idx=1&sn=ac2669c690efc4373f81515160269e70&chksm=97a3c5eba0d44cfdfd8238af5682220cfd979b4ae7fae10121ebe53c122a3b8d1abf7385168c#rd

  - 20. Go日志输出到文件
  - 21. recover方式的异常处理
  - 22. Go HTTP请求重定向

### 第八篇（编号 23–25）

- 代码目录：`code_08`
- 关键词：指针、channel
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247485558&idx=1&sn=b19a67e3a47d7098219d9aacdeb2e6ab&chksm=97a3c59ba0d44c8d51e763d63d1469deab5d5ce511d19b5efaa4a576bce77e5d8326129b371e#rd

  - 23. 优雅的关闭Go程序
  - 24. 指针声明后未赋值前不能直接操作
  - 25. channel方式代替time.Sleep

### 第九篇（编号 26–27）

- 代码目录：`code_09`
- 关键词：指针、数组
- 难度：⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247485574&idx=1&sn=66a307a7b05e9a6784613a1891ecb736&chksm=97a3c56ba0d44c7d747ff0a28cd647f99aee835953b617c48448ba89da3a50a087c1edcea8c8#rd

  - 26. 遍历指针数组 [该问题在Go1.22版本已修复]
  - 27. 检查nil以提升程序安全性和健壮性

### 第十篇（编号 28–30）

- 代码目录：`code_10`
- 关键词：string、go Test、slice
- 难度：⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247485598&idx=1&sn=4eb0ad69d6031aa83a20f8d6d9c1b534&chksm=97a3c573a0d44c656213ba1109dc34e4e4bb1f112055ffd7b048dc89a9454ccfc4bb4059d56b#rd

  - 28. Go string的长度
  - 29. Go优雅的Test方法
  - 30. slice的各种截取

### 第十一篇（编号 31–33）

- 代码目录：`code_11`
- 关键词：函数式编程、map、slice
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247485631&idx=1&sn=947fcd1308b469ab6a91ebba36e8dfc1&chksm=97a3c552a0d44c44ce63df8a55402c55711e073682b428d209e21fe401a4fe4301f1b79fc9bc#rd

  - 31. Go函数式编程
  - 32. 不建议map使用指针类型作为Key
  - 33. 直接使用值为nil的slice和map

### 第十二篇（编号 34–35）

- 代码目录：`code_12`
- 关键词：HTTP、JSON序列化
- 难度：⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247485864&idx=1&sn=ed7b74e37eff86624d38ec018426e6e8&chksm=97a3c445a0d44d532a8863cadc65d3c636974dc9c2eee76692ac189a36e52d5aa64abab68e27#rd

  - 34. Go库函数和Protobuf函数在JSON序列化Message类型结构体上的不同
  - 35. Go HTTP全局异常处理器

### 第十三篇（编号 36–37）

- 代码目录：`code_13`
- 关键词：HTTP
- 难度：⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247486035&idx=1&sn=fc5570fb9cd3726cbca24330135c3f90&chksm=97a3c7bea0d44ea86884de45f9b08a0d3702d6a3b8f47db80200cdd000b623771233e1a7dda1#rd

  - 36. Go HTTP文件上传下载
  - 37. Go程序弹出浏览器

### 第十四篇（编号 38–40）

- 代码目录：`code_14`
- 关键词：init函数、并发
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247486075&idx=1&sn=47ca00c91c513dfcbfeceb6712c87d6a&chksm=97a3c796a0d44e80c1961cd90572e3c4a8b34db33b3022c873fcee3e73ddc4cdd8682e4b4f0f#rd

  - 38. init()函数的执行机制
  - 39. sync.Once同步原语
  - 40. Go进行保留小数的运算

### 第十五篇（编号 41–43）

- 代码目录：`code_15`
- 关键词：链式编程
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247486091&idx=1&sn=d54ef1b75d10e73a7a5d8e6c6462315b&chksm=97a3c766a0d44e708d89b2e98b6c785fddad3f333711eace422f69e97dfda0025ef4420cff8d#rd

  - 41. Go程序跟踪函数的执行时间
  - 42. Go链式编程
  - 43. 结构体值接收者和指针接收者实现接口的区别

### 第十六篇（编号 44–46）

- 代码目录：`code_16`
- 关键词：slice、defer
- 难度：⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247486178&idx=1&sn=42542503036027f2d59a8b4d0e0ef81e&chksm=97a3c70fa0d44e19415182b85579717790ddb7880376cb106e038f8c36896371649bc80f7a11#rd

  - 44. 切片的长度和容量
  - 45. for循环中使用defer
  - 46. Go语言TrimLeft函数

### 第十七篇（编号 47–48）

- 代码目录：`code_17`
- 关键词：Cgo、定时任务
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247486758&idx=1&sn=e430a3f037aa926acfad8037d28434b2&chksm=97a3c0cba0d449dd6bd626a5707f32fe2a3f6e8652ccb2b8db49539389a7208da115c6b51571#rd

  - 47. Go定时任务
  - 48. Cgo简单使用

### 第十八篇（编号 49–51）

- 代码目录：`code_18`
- 关键词：fmt
- 难度：⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247487042&idx=1&sn=4811102b28eae8c8c9c88ac2e86ba97d&chksm=97a3c3afa0d44ab96b57a435a49c473afb867b83d125c4662fe8f808548b0d3cc96eaf6e46eb#rd

  - 49. 使用下划线增加数字可读性
  - 50. 格式化方法中多次使用相同参数
  - 51. 数组的模糊计数

### 第十九篇（编号 52–52）

- 代码目录：`code_19`
- 关键词：goto
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247487204&idx=1&sn=7bf189222e5ccb10b89d7da50de10714&chksm=97a3c309a0d44a1fb1212ae0aadbf2288d0bdc475cfa25c9db65e4589b5fc8b208fdf60f0e02#rd

  - 52. goto语法和label的使用

### 第二十篇（编号 53–55）

- 代码目录：`code_20`
- 关键词：slice、map、类型转换、字符串拼接
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s/X02cUHcv8MtBfMYWrmuoqw

  - 53. 使用slice和map的内置函数
  - 54. 避免不必要的类型转换
  - 55. 优雅的字符串拼接方式

### 第二十一篇（编号 56–58）

- 代码目录：`code_21`
- 关键词：defer、channel
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247487559&idx=1&sn=de4eab08828a71e7d0344b63759eaf21&chksm=97a3ddaaa0d454bcc2088faa1473be59d6d7ce57b9d27659b33f1b454d73cb9e3e4c795e7cad#rd

  - 56. errors.Is方法与==两种方式进行error比较
  - 57. 带缓冲channel和无缓冲channel区别
  - 58. defer func() 函数返回值

### 第二十二篇（编号 59–61）

- 代码目录：`code_22`
- 关键词：变量类型
- 难度：⭐
- 原文：https://mp.weixin.qq.com/s/aGMyTg7HAstfrG5O9h_xjA

  - 59. Go有符号类型和无符号类型
  - 60. Go数组和切片
  - 61. Go结构体类型比较

### 第二十三篇（编号 62–64）

- 代码目录：`code_23`
- 关键词：go module`
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s?__biz=MzIxNDc2ODc3MA==&mid=2247487736&idx=1&sn=b183069cbca46cffcbdcfce7b8cc6565&chksm=97a3dd15a0d454036e9dad64c82e323c3d24d87eb0c57b75b62c862838ca57c615207c053500#rd

  - 62. Go Module控制Go版本
  - 63. int转string注意事项
  - 64. Go项目查看mod依赖关系

### 第二十四篇（编号 65–66）

- 代码目录：`code_24`
- 关键词：interface
- 难度：⭐
- 原文：https://mp.weixin.qq.com/s/nUefNaAmi6bEAselB9QJmg

  - 65. go interface{}类型校验
  - 66. go mod tidy验签失败

### 第二十五篇（编号 67–69）

- 代码目录：`code_25`
- 关键词：Gin、slice、并发
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s/noB16PTbMmykmQKda43FPA

  - 67. 使用atomic包实现无锁并发控制
  - 68. Gin框架的中间件机制
  - 69. 搞懂nil切片和空切片

### 第二十六篇（编号 70–71）

- 代码目录：`code_26`
- 关键词：string、文件哈希值
- 难度：⭐
- 原文：https://mp.weixin.qq.com/s/7rA1nPan70Du3vQlEGrG8g

  - 70. string转[]byte是否会发生内存拷贝
  - 71. Go程序获取文件的哈希值

### 第二十七篇（编号 72–74）

- 代码目录：`code_27`
- 关键词：Scan函数、debug.Stack()、条件编译
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s/59i5_CmzVr19U32t2Ht2_Q

  - 72. Go语言中的Scan函数
  - 73. debug.Stack()打印堆栈信息
  - 74. Go条件编译

### 第二十八篇（编号 75–76）

- 代码目录：`code_28`
- 关键词：函数调用栈、select{}
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s/9zdsKi44uHXZ0HPSuJW9Ww

  - 75. runtime.Caller(1)获取调用者信息
  - 76. for循环 + select{}语法

### 第二十九篇（编号 77–80）

- 代码目录：`code_29`
- 关键词：新版内置函数
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s/cgjk4zxBeTLUbgL3n2yJqA

  - 77. 可变类型比较
  - 78. Slice 最大值与最小值
  - 79. Map 转换为 Slice
  - 80. Map 合并

### 第三十篇（编号 81–82）

- 代码目录：`code_30`
- 关键词：抽象语法树、slice
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s/gpDDtAd_1lXmCMpXMqgNyw

  - 81. 切片共享底层数组
  - 82. 获取Go函数的注释

### 第三十一篇（编号 83–84）

- 代码目录：`code_31`
- 关键词：内存对齐、空struct{}
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s/SaQcPRgtpXOzkCrLZDtF1g

  - 83. Go struct内存对齐
  - 84. 使用空结构体(struct{})节省内存

### 第三十二篇（编号 85–86）

- 代码目录：`code_32`
- 关键词：map
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s/ntn-m66mOODPUFnq9LRoiQ

  - 85. sync.Map的原理和使用方式
  - 86. 实现有序的Map

### 第三十三篇（编号 87–90）

- 代码目录：`code_33`
- 关键词：Validator、sync.Pool、sync.WaitGroup、nil的语义陷阱
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s/4pDo0jomeF6GQPOx238EBA

  - 87. Validator自定义校验规则
  - 88. sync.Pool优化对象复用
  - 89. sync.WaitGroup的正确使用
  - 90. nil的语义陷阱

### 第三十四篇（编号 91–92）

- 代码目录：`code_34`
- 关键词：sync.Mutex、锁复制、堆栈、goroutine
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s/M_DXP-nwvekq-0mxo2G-yA

  - 91. sync.Mutex锁复制导致的异常
  - 92. Go堆栈机制下容易导致的并发问题

### 第三十五篇（编号 93–94）

- 代码目录：`code_35`
- 关键词：循环依赖、堆栈、goroutine、panic
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s/6RABbLbpgwHq6gRIiI3Xxw

  - 93. 循环依赖导致栈溢出
  - 94. 无法捕获子协程的panic

### 第三十六篇（编号 95–97）

- 代码目录：`code_36`
- 关键词：gops工具、变量交换、编译
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s/iDmztgNcQGbBKDRhqN90hA

  - 95. 使用gops获取正在运行的Go进程
  - 96. 将静态文件编译到Go程序中
  - 97. Go语言通过多重赋值实现变量值交换

### 第三十七篇（编号 98–100）

- 代码目录：`code_37`
- 关键词：序列化、字符串、代码块
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s/EA7wUi65WjUMas75MocpjA

  - 98. Go结构体非导出字段不会被序列化
  - 99. Go语言的字符串是不可变
  - 100. 代码块{}的作用范围

### 第三十八篇（编号 101–102）

- 代码目录：`code_38`
- 关键词：make、new、string、byte
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s/h_wqQn-fbrlAkGEomI_VCA

  - 101. new和make的区别
  - 102. Go语言的string和byte

### 第三十九篇（编号 103–105）

- 代码目录：`code_39`
- 关键词：context、slice、cas
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s/dMmARoyPQCiZLzqnLHSseA

  - 103. context的超时控制是如何实现的？
  - 104. slice不是并发安全的
  - 105. Go语言中的CAS

### 第四十篇（编号 106–107）

- 代码目录：`code_40`
- 关键词：子协程、map
- 难度：⭐⭐
- 原文：https://mp.weixin.qq.com/s/lNdgFov23DrG5J-82sE71Q

  - 106. 子协程panic的后果与解决方案
  - 107. Go语言中map解决哈希冲突的机制

### 第四十一篇（编号 108–109）

- 代码目录：`code_41`
- 关键词：空值、flag
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s/0WiTpXaOkkPNlpMcn3hxFQ

  - 108. Go语言的空值
  - 109. flag包使用过程中需要注意的问题

### 第四十二篇（编号 110–112）

- 代码目录：`code_42`
- 关键词：加密、内存
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s/Mms6laMLRWGaKgVqshfJoQ

  - 110. Go语言进行sha256加密
  - 111. JSON解析时int溢出问题
  - 112. time.After的内存泄漏

### 第四十三篇（编号 113–115）

- 代码目录：`code_43`
- 关键词：select、defer、goroutine
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s/_n5Tgz7KHmixpwyngB7hew

  - 113. select和for循环的死锁问题
  - 114. defer改变函数返回值
  - 115. 如何优雅地停止 goroutine

### 第四十四篇（编号 116–120）

- 代码目录：`code_44`
- 关键词：channel
- 难度：⭐⭐⭐
- 原文：https://mp.weixin.qq.com/s/xPQT_uXb_piPY3vRZhtidw

  - 116. 死锁问题：写入缓冲区满了，读取方无法读取
  - 117. 错误地不关闭 Channel，导致接收方无法判断何时停止
  - 118. 错误地在接收端关闭 Channel，导致 panic
  - 119. 读取已关闭的 Channel 时处理不当
  - 120. 向已关闭的 Channel 写入数据导致 panic

## 关键词反查

- **Cgo**：第十七篇
- **Gin**：第二十五篇
- **HTTP**：第五篇, 第七篇, 第十二篇, 第十三篇
- **JSON序列化**：第十二篇
- **Scan函数**：第二十七篇
- **Validator**：第三十三篇
- **byte**：第三十八篇
- **cas**：第三十九篇
- **channel**：第八篇, 第二十一篇, 第四十四篇
- **context**：第一篇, 第三十九篇
- **debug.Stack()**：第二十七篇
- **defer**：第十六篇, 第二十一篇, 第四十三篇
- **flag**：第四十一篇
- **fmt**：第十八篇
- **go Test**：第十篇
- **go module`**：第二十三篇
- **gops工具**：第三十六篇
- **goroutine**：第三篇, 第五篇, 第三十四篇, 第三十五篇, 第四十三篇
- **goruntine**：第六篇
- **goto**：第十九篇
- **init函数**：第十四篇
- **interface**：第二十四篇
- **iota**：第四篇
- **json**：第四篇
- **make**：第三十八篇
- **map**：第一篇, 第十一篇, 第二十篇, 第三十二篇, 第四十篇
- **new**：第三十八篇
- **nil的语义陷阱**：第三十三篇
- **omitempty**：第四篇
- **panic**：第三十五篇
- **pprof**：第六篇
- **select**：第四十三篇
- **select{}**：第二十八篇
- **slice**：第三篇, 第十篇, 第十一篇, 第十六篇, 第二十篇, 第二十五篇, 第三十篇, 第三十九篇
- **string**：第十篇, 第二十六篇, 第三十八篇
- **sync.Mutex**：第三十四篇
- **sync.Pool**：第三十三篇
- **sync.WaitGroup**：第三十三篇
- **代码块**：第三十七篇
- **内存**：第四十二篇
- **内存对齐**：第三十一篇
- **函数**：第二篇
- **函数式编程**：第十一篇
- **函数调用栈**：第二十八篇
- **加密**：第四十二篇
- **包依赖**：第二篇
- **变量交换**：第三十六篇
- **变量声明**：第二篇
- **变量类型**：第二十二篇
- **堆栈**：第三十四篇, 第三十五篇
- **子协程**：第四十篇
- **字符串**：第三十七篇
- **字符串拼接**：第二十篇
- **定时任务**：第十七篇
- **并发**：第十四篇, 第二十五篇
- **序列化**：第三十七篇
- **异常处理**：第七篇
- **循环依赖**：第三十五篇
- **抽象语法树**：第三十篇
- **指针**：第八篇, 第九篇
- **数组**：第九篇
- **文件哈希值**：第二十六篇
- **断言**：第五篇
- **新版内置函数**：第二十九篇
- **日志**：第七篇
- **条件编译**：第二十七篇
- **空struct{}**：第三十一篇
- **空值**：第四十一篇
- **类型转换**：第二十篇
- **编译**：第三十六篇
- **链式编程**：第十五篇
- **锁复制**：第三十四篇
