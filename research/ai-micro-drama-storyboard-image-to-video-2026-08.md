# AI 微短剧“先故事板图片，再生成视频”工作流调研

**调研日期：** 2026-08-21  
**问题：** 是否应把中文 3D AI 微短剧改成“角色与空间资产 → 故事板图片 → 视频”？

## 结论

这种工作流真实存在，并且已经被传统影视预演与多家 AI 视频产品采用。

- Adobe Firefly Boards 官方教程演示：先生成故事板帧，选中该帧，再转换为 Image to video。
- Google Veo 官方文档演示：先用图像模型生成图片，再把该图片作为视频初始图。
- Runway 官方建议用角色参考保持跨图片、跨视频的一致性，并把成功的具体场景画面保存为新参考。
- Seedance 2.5 官方支持图片、视频、音频和白模等多模态参考，能够理解构图、场景、角色、道具、走位和机位。

因此，适合当前项目的新版流程是：

~~~text
剧本
→ 角色多视图、场景参考图/多视图、道具图
→ 文字分镜与动作审查
→ 为每个视频段生成一张干净的 16:9 故事板画面
→ 审查人物站位、视线、门内外关系、主光和道具状态
→ 引用故事板画面、人物多视图和必要道具图生成视频
→ 复杂动作增加 animatic、白模或动作参考
~~~

不要把四宫格、九宫格、带箭头文字的故事板设计板直接作为视频输入。多格、文字、格线、重复人物和多个机位可能被模型误认为同一画面内容。

## 一、成熟实践

### 传统影视故事板与 animatic

Autodesk 把 storyboarding 定义为在搭景和动画前规划场景的方法；每张板可规划 camera shot，模型、布景和动画据此构建。MotionBuilder 支持把故事板图片放入镜头轨道并安排顺序与时长。

Adobe 将故事板定义为按时间顺序排列的视觉镜头；animatic 则把板放进时间轴，加入运动、对白和声音，用于检验节奏。

这说明静态板适合锁构图、人物位置、空间和镜头意图，但不能证明动作速度、口型、物理与剪辑节奏成立。

### Adobe Firefly Boards

Adobe 官方把 Firefly Boards 定位为 AI storyboard 工具，用于规划场景、角色与连续镜头。官方教学明确演示：选中故事板 frame，点击 Convert，再选择 Image to video，该图片自动成为视频起始画面。

这是与用户设想最接近的产品化流程：

~~~text
故事板画面 → 选中画面 → Image to video
~~~

### Google Veo

Google Veo 3.1 官方文档直接给出两步示例：先用 Gemini 图像模型生成图片，再将该图片用于 Veo 视频生成。文档同时区分：

- 初始图片：用于动画化的完整起始画面；
- 最终图片：可选的结束画面；
- 参考图片：用于内容和风格参考，不一定成为首帧。

所以“故事板画面”和“角色/道具独立参考”可以组合使用，但职责不同。

### Runway

Runway 官方说明角色参考图可以作为后续图片与视频生成的视觉锚点；成功的具体场景画面也可以继续保存为新参考。Gen-4 官方强调角色、地点、道具跨场景一致，以及从不同角度重新生成。

这支持：

~~~text
角色多视图 → 合成角色出现在具体场景和机位中的故事板画面 → 用该画面指导视频
~~~

### Seedance 2.5

Seedance 2.5 官方说明单次最多支持 30 张图片、10 段视频和 10 段音频参考，能够理解构图、场景、风格、角色与道具。官方还展示：

- 多张独立图片分别参考场地、人物、乐器和观众；
- 白模负责相机运动、节奏、景别变化、人物轨迹和调度；
- 普通图片负责角色设计、场景、材质、灯光和色彩；
- 时间戳可控制特定时段的叙事、机位、动作和节奏。

官方也承认复杂运动的物理合理性和多主体交互稳定性仍有提升空间。静态画面正确，不代表复杂动作已经成立。

## 二、四种概念必须区分

| 类型 | 作用 | 是否成为视频画面 | 适用方式 |
|---|---|---:|---|
| 传统故事板 | 镜头顺序、构图、叙事、机位规划 | 否 | 内部审查 |
| Animatic / previs | 验证时长、动作、剪辑和声音 | 否 | 复杂段动态审查 |
| 初始图 I2V | 锁定视频开始时的完整画面 | 是 | 单镜或精确起始构图 |
| Reference-to-video | 分别参考角色、场景、道具、运动和风格 | 不一定 | Seedance 全能参考 |

用户提出的新流程应定义为：先把角色、空间和道具合成为“该生成段的一张干净电影画面”，再用它作为构图/调度参考生成视频；不是上传传统多格故事板拼图。

## 三、用于视频的故事板画面标准

每张图必须：

- 单张横向 16:9 完整电影画面；
- 只出现当前段需要的人物；
- 人物处于可以自然开始运动的姿势；
- 角色位置、身体朝向、视线、手持物和门窗状态明确；
- 主光方向正确；
- 没有四宫格、九宫格、文字、箭头、镜号、水印和设计板边框；
- 不带入人物多视图的正侧背多人排版；
- 不把动作高潮姿势当作动作起点。

建议命名为“故事板画面”，而不是“首帧”。在 Seedance 全能参考模式中，它可以只控制构图和调度，不一定强制成为数学意义上的第一帧。

## 四、每段一张还是多张

### 一张即可

- 固定镜头对白；
- 单人反应；
- 单一连续动作；
- 机位不变、人物不跨空间边界；
- 只需锁构图、站位与光线。

### 优先拆段

- 室内出门、关门、挂牌后，又有外人进入；
- 门先关闭，随后人物还要进入；
- 同段跨多个空间；
- 多人、道具交接和复杂对白同时发生；
- 一张图无法表达动作前后，又不产生重复人物。

这类情况先拆为多个视频段，每段各一张故事板画面。

### 使用 2–4 张独立画面或动态参考

- 打斗、追逐、舞蹈；
- 大幅运镜与遮挡转场；
- 多人交互；
- 复杂手部、穿戴、上下车、开锁；
- 动作前后必须精确命中。

这些段落应使用 2–4 张独立画面做 animatic/动作可达性检查，或增加动作视频、白模、motion reference。不要把多张图拼成一张上传。

## 五、推荐的 Seedance 输入

### 生成故事板图片

~~~text
@人物多视图
@当前场景版本多视图
@必要道具图
+ 故事板图片 Prompt
~~~

输出：一张无排版、无文字、无箭头的 16:9 电影画面。

### 生成视频

~~~text
@故事板画面
@人物多视图（只上传本段人物）
@必要道具图（仅当形状或状态容易漂移）
+ 简洁视频 Prompt
~~~

通常不再上传场景多视图，因为场景已经合成进故事板画面；如果镜头需要离开故事板机位、展示画面之外的空间，才补当前场景多视图。

参考职责：

- 故事板画面：构图、机位、人物站位、场景状态和主光；
- 人物多视图：身份、脸、服装和体态；
- 道具图：关键道具形状、材质和当前状态；
- 场景多视图（按需）：镜头离开原机位后的空间地理；
- 动作视频/白模（高风险段）：动作轨迹、走位、运镜和节奏。

## 六、推荐工作流

~~~text
01 创意简报
→ 02 故事节拍
→ 03 完整剧本
→ 04 角色场景与动作空间
→ 05 视觉资产提示词
→ 实际生成角色多视图、场景参考图、场景多视图、道具图
→ 06 文字分镜与运镜设计
→ 07 故事板图片 Prompt
→ 实际生成并选定每个视频段的故事板画面
→ 08 即梦视频 Prompt
→ 09 制作清单与终检
~~~

资产门禁：没有实际角色图和场景多视图时，可以写故事板 Prompt，但不能声称故事板完成；没有实际选定的故事板画面时，不进入最终视频 Prompt。

## 七、收益

- 人物与空间在进入视频模型前已经合成，减少站位、视线、门内外和主光漂移；
- 花费视频生成次数前，先发现关门、挂牌、递物与构图错误；
- 视频 Prompt 更短，只写动作、运镜、对白和声音；
- 每段有可视化输入，单步调试直观；
- 故事板画面可人工审查和局部重生成。

## 八、风险

- 静态图会锁住错误动作；
- 一张图不能验证动作路径和节奏；
- 全量生图会增加制作成本；
- 故事板图、人物图和文字冲突时会产生混合结果；
- 多格板会带来重复人物、格线和文字污染；
- 对话口型、复杂物理和多人交互仍需小样或动态参考。

## 九、最终建议

可以采用新的方向：

> 默认每个视频段先生成一张干净的 16:9 故事板画面，再根据该画面生成视频；复杂段先拆分，只有无法拆分的高风险段才增加多张独立关键姿态或动态参考。

这比“人物多视图 + 场景多视图直接进视频”更适合单步调试，也更容易在视频生成前发现空间与常识错误。

但不要把传统多格故事板拼图当视频输入，也不要取消动作常识、空间边界、台词覆盖和 animatic 检查。

## 一手来源

以下来源均于 2026-08-21 访问：

- [ByteDance Seed: Introducing Seedance 2.5](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)
- [ByteDance Seed: Seedance 2.0 Official Launch](https://seed.bytedance.com/en/blog/seedance-2-0-official-launch)
- [ByteDance Seed: Seedance 2.5](https://seed.bytedance.com/en/seedance2_5)
- [Adobe Firefly: AI storyboard generator](https://www.adobe.com/il_en/products/firefly/features/storyboard.html)
- [Adobe Learn: Storyboard a commercial concept video in Firefly Boards](https://www.adobe.com/learn/firefly/web/create-commercial-storyboard-firefly-boards)
- [Adobe Firefly Boards: Partner models to generate videos](https://helpx.adobe.com/ee/firefly/web/create-mood-boards/firefly-boards/partner-models-to-generate-videos.html)
- [Adobe Firefly: Generate videos using images](https://helpx.adobe.com/cn/firefly/web/work-with-audio-and-video/work-with-video/generate-videos-using-images.html)
- [Adobe Firefly Video Guide](https://www.adobe.com/cc-shared/assets/pdf/business/teams/resources/whitepapers-ebooks/sdk/firefly-video-guide.pdf)
- [Google AI for Developers: 使用 Veo 3.1 生成视频](https://ai.google.dev/gemini-api/docs/veo?hl=zh-cn)
- [Google: Veo updates in Flow](https://blog.google/technology/ai/veo-updates-flow/)
- [Runway: How to use character references in AI](https://runway.com/resources/ai-character-references-tips)
- [Runway Research: Introducing Runway Gen-4](https://runway.com/research/introducing-runway-gen-4)
- [Autodesk MotionBuilder: About Storyboarding](https://help.autodesk.com/view/MOBPRO/2026/ENU/index.html?guid=GUID-0F0C926B-6C98-43C2-96AB-167EAE70C03F)
- [Autodesk MotionBuilder: Creating a storyboard](https://help.autodesk.com/cloudhelp/2024/ENU/MotionBuilder/files/GUID-A0B77302-7D23-454E-9ECD-A82038CA7D19.htm)
- [Adobe: Storyboard for Animation](https://www.adobe.com/uk/creativecloud/animation/discover/animation-storyboarding.html)
- [Adobe: Animatics](https://www.adobe.com/uk/creativecloud/animation/discover/animatics.html)
