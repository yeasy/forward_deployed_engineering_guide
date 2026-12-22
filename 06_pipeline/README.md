# 第六章：自动化交付流水线

自动化交付流水线把“从变更到生产”的关键判断变成可重复、可审计、可回滚的工程系统。对 FDE 来说，这条流水线还要适应客户现场：客户自有基础设施、受限网络、离线镜像仓库、监管发布窗口、客户安全团队审批、运维接管，以及不依赖供应商临时登录的回滚路径。

可部署制品和发布证据应分开管理：镜像或包按 digest 固化，SBOM、provenance（来源证明）、签名、测试报告、扫描结果、发布单和验收证据作为证据包绑定到同一个 digest。环境变更不从个人终端直接执行，统一经过基础设施即代码、环境仓库、GitOps 控制器和发布门禁，并由运行观测补齐审计线。

6.1 讨论持续集成与持续交付如何缩短反馈回路，并产出现场可验证的制品包；6.2 说明为什么把 Git 作为期望状态的协作边界，以及如何补齐运行态审计；6.3 用基础设施即代码管理网络、计算、权限和客户环境的版本；6.4 讨论环境提升、回滚和变更追溯；6.5 把发布策略、质量门禁、数据与 AI 资产、SLSA 和 SBOM 放到同一条发布控制线上。

下图按一次变更的先后排列这些环节，蓝色为本章各节。

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 30, "rankSpacing": 30, "padding": 10, "wrappingWidth": 300}}}%%
flowchart TB
    accTitle: 从变更到生产的发布控制线
    accDescr: 变更经 6.1 持续集成产出制品和证据包。制品登记到环境仓库，基础设施由 6.3 的代码准备，二者与证据包一起进入 6.5 质量门禁。通过后由 6.2 的 GitOps 收敛环境，再按 6.5 渐进发布。指标达标则生产运行，越界则按 6.4 暂停、回滚或降级。未通过门禁的变更停止提升。
    A(["代码、数据或 AI 资产变更"]) --> B("6.1 持续集成<br/>快速反馈、系统验证、固化证据")
    B --> E("6.4 环境提升<br/>登记制品 digest 与 release manifest")
    B -->|"发布证据包"| F{{"6.5 质量门禁<br/>证据与配置都通过？"}}
    A ~~~ G("6.3 基础设施即代码<br/>准备网络、计算和权限")
    G --> F
    E --> F
    F -->|"通过"| H("6.2 GitOps<br/>收敛应用与策略状态")
    F -->|"未通过"| X("停止提升")
    H --> I{{"6.5 渐进发布<br/>观察窗口内指标达标？"}}
    I -->|"达标"| J(["生产运行<br/>反馈进入下一次变更"])
    I -->|"越界"| K("6.4 暂停、回滚或降级")
    classDef blue fill:#EDF5FF,stroke:#4589FF,color:#161616
    classDef bad fill:#FFF1F1,stroke:#FA4D56,color:#161616
    class B,E,F,G,H,I blue
    class X,K bad
    linkStyle 7,10 stroke:#FA4D56
```
