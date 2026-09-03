export const meta = {
  name: 'ai-micro-drama',
  description: '将主题逐步制作成中文3D微短剧；先生成并选定故事板画面，再写即梦视频Prompt。',
  whenToUse: '用户要把主题做成2到5分钟中文3D微短剧，或说推进、做分镜、做故事板图片、做即梦Seedance提示词时使用。',
  config: { backend: 'traex' },
  phases: [
    { title: '创意', detail: '确定核心冲突、钩子、反转和时长。' },
    { title: '剧本', detail: '写故事节拍与可拍中文剧本。' },
    { title: '审读', detail: '独立检查冲突、可拍性和反转伏笔。' },
    { title: '制作设计', detail: '设计角色、场景、动作空间、主光和视觉资产。' },
    { title: '分镜', detail: '设计构图、行动轴、运镜和镜头交接。' },
    { title: '故事板画面', detail: '根据实际资产写每个视频段的单张故事板图片Prompt。' },
    { title: 'Seedance', detail: '根据用户实际选定的故事板画面写即梦视频Prompt。' },
    { title: '终检', detail: '检查故事、空间、动作、台词和段末接口。' },
  ],
}

const BRIEF_SCHEMA = { type: 'object', required: ['file', 'markdown', 'nextStep'], properties: { file: { const: '01-创意简报.md' }, markdown: { type: 'string' }, nextStep: { type: 'string' } } }
const SCRIPT_SCHEMA = { type: 'object', required: ['beatsFile', 'screenplayFile', 'beatsMarkdown', 'screenplayMarkdown', 'nextStep'], properties: { beatsFile: { const: '02-故事节拍.md' }, screenplayFile: { const: '03-完整剧本.md' }, beatsMarkdown: { type: 'string' }, screenplayMarkdown: { type: 'string' }, nextStep: { type: 'string' } } }
const REVIEW_SCHEMA = { type: 'object', required: ['issues', 'advice'], properties: { issues: { type: 'array', items: { type: 'string' } }, advice: { type: 'string' } } }
const DESIGN_SCHEMA = { type: 'object', required: ['assetFile', 'promptFile', 'assetMarkdown', 'promptMarkdown', 'nextStep'], properties: { assetFile: { const: '04-角色场景与动作空间.md' }, promptFile: { const: '05-视觉资产提示词.md' }, assetMarkdown: { type: 'string' }, promptMarkdown: { type: 'string' }, nextStep: { type: 'string' } } }
const STORYBOARD_SCHEMA = { type: 'object', required: ['file', 'markdown', 'nextStep'], properties: { file: { const: '06-分镜与运镜设计.md' }, markdown: { type: 'string' }, nextStep: { type: 'string' } } }
const STORYBOARD_IMAGE_SCHEMA = { type: 'object', required: ['file', 'markdown', 'nextStep'], properties: { file: { const: '07-故事板图片提示词.md' }, markdown: { type: 'string' }, nextStep: { type: 'string' } } }
const SEEDANCE_SCHEMA = { type: 'object', required: ['file', 'markdown', 'nextStep'], properties: { file: { const: '08-即梦视频提示词.md' }, markdown: { type: 'string' }, nextStep: { type: 'string' } } }
const FINAL_SCHEMA = { type: 'object', required: ['file', 'markdown'], properties: { file: { const: '09-终检报告.md' }, markdown: { type: 'string' } } }

const input = args || {}
let mode = input.mode || 'brief'
const topic = input.topic || '用户尚未提供主题'
const materials = input.materials || '没有额外材料'
const current = input.current || '没有现有Markdown；请从当前步骤创建新草案。'
const visualAssets = input.visualAssets || ''
const storyboardImages = input.storyboardImages || ''

const hasActualRefs = value => {
  if (typeof value !== 'string') return false
  const normalized = value.trim()
  return normalized.length > 0 && !['无', '没有', '暂无', 'none'].includes(normalized.toLowerCase())
}

const rules = [
  '只做中文3D CG横向16:9微短剧，目标2到5分钟。',
  '必须有核心事件、至少两方人物冲突、可见选择和结尾反转。',
  '所有用户文件只写清楚易懂的Markdown；不要输出JSONL、内部ID、hash或accepted状态。',
  '构图说明前中后景、主体位置、入口出口和关键障碍；互动时写身体朝向、视线先后和遮挡关系。',
  '人物跨区时写外部起点、可见路线、跨过边界和停点，不让人物凭空换到边界另一侧。',
  '每场只有一个清楚的主光来源和方向。运镜服务信息、压力、关系或行动，没有理由就固定。',
  '每个即梦生成段先用实际人物、当前场景版本参考图和道具资产生成一张干净的16:9故事板画面；无排版、无多格、无文字、无箭头。',
  '最终视频Prompt的入参只能是@故事板画面、@本段人物多视图和@必要道具图；不得再引用场景参考图、场景多视图或声音参考。',
].join('\n')
const context = '主题：' + topic + '\n材料：' + materials + '\n实际视觉资产：' + (visualAssets || '未提供') + '\n实际选定故事板画面：' + (storyboardImages || '未提供') + '\n当前内容：\n' + current + '\n共同规则：\n' + rules

if (mode === 'advance') {
  if (current.indexOf('01-创意简报.md') < 0) mode = 'brief'
  else if (current.indexOf('03-完整剧本.md') < 0) mode = 'script'
  else if (current.indexOf('04-角色场景与动作空间.md') < 0) mode = 'design'
  else if (current.indexOf('06-分镜与运镜设计.md') < 0) mode = 'storyboard'
  else if (current.indexOf('07-故事板图片提示词.md') < 0) mode = 'storyboardImage'
  else if (current.indexOf('08-即梦视频提示词.md') < 0) mode = 'seedance'
  else mode = 'final'
  log('推进到阶段：' + mode)
}

if (mode === 'storyboardImage' && !hasActualRefs(visualAssets)) {
  return { report: '还不能生成07-故事板图片提示词.md：没有实际人物多视图、当前场景版本参考图和必要道具图。请提供可在即梦中引用的资产名称后再说“推进”。', mode }
}

if (mode === 'seedance' && !hasActualRefs(storyboardImages)) {
  return { report: '还不能生成08-即梦视频提示词.md：没有实际选定的故事板画面。请先按07生成图片，选定每段使用的故事板画面并提供@名称，然后再说“推进”。', mode }
}

const jobs = {
  brief: { phase: '创意', label: '创意导演', schema: BRIEF_SCHEMA, prompt: '你是创意导演。创建01-创意简报.md草案。用普通中文写可拍核心冲突、至少两方人物、开场钩子、反转伏笔和结尾反转。不要写剧本或内部术语。', render: r => r.markdown },
  script: { phase: '剧本', label: '编剧', schema: SCRIPT_SCHEMA, prompt: '你是编剧。输出02-故事节拍.md和03-完整剧本.md草案。故事在2到5分钟内完整讲完；每场写目标、阻碍、行动转向和结果。反转回扣前面出现的视觉锚点。用可拍动作和自然对白，不写镜头术语。', render: r => r.beatsMarkdown + '\n\n' + r.screenplayMarkdown },
  review: { phase: '审读', label: '剧本审读', schema: REVIEW_SCHEMA, prompt: '你是剧本审读。只检查冲突、人物目标、场景转向、反转伏笔、物理常识和时长。每个问题说明文件位置、影响和最小修改，不重写全文。', render: r => r.advice },
  design: { phase: '制作设计', label: '制作设计师', schema: DESIGN_SCHEMA, prompt: '你是制作设计师。输出04-角色场景与动作空间.md和05-视觉资产提示词.md。人物只做纯净背景多视图。场景先根据剧本动作设计详细参考图，再交给小逻-场景四视图；日夜、历史、损坏和占用状态分别建场景版本。写清入口出口、动作路线、净空区、边界物、唯一主光和道具状态。', render: r => r.assetMarkdown + '\n\n' + r.promptMarkdown },
  storyboard: { phase: '分镜', label: '分镜导演', schema: STORYBOARD_SCHEMA, prompt: '你是分镜导演。输出06-分镜与运镜设计.md。每镜写叙事目的、横屏层次、主体位置、主光、行动轴、身体朝向、视线、连续动作、运镜动机、声音和下一镜继承。复杂门内外、跨区、递物和多人交互先拆成空间因果清楚的视频段。', render: r => r.markdown },
  storyboardImage: { phase: '故事板画面', label: '故事板画面师', schema: STORYBOARD_IMAGE_SCHEMA, prompt: '你是故事板画面师。输出07-故事板图片提示词.md。每个即梦生成段引用实际人物多视图、当前场景版本参考图和必要道具图，生成一张单张横向16:9中文3D CG电影画面。选择动作开始前、身体可自然启动的瞬间；写清机位、前中后景、人物站位、身体朝向、视线、持物、门窗状态、动作路线和唯一主光。禁止四宫格、九宫格、文字、箭头、镜号、边框、水印、重复人物和多个时间状态。写完后停下，等待用户实际生成并选图。', render: r => r.markdown },
  seedance: { phase: 'Seedance', label: 'Seedance 提示词师', schema: SEEDANCE_SCHEMA, prompt: '你是Seedance提示词师。输出08-即梦视频提示词.md。每段只写一条可直接复制到即梦的自然中文Prompt，视频入参只能引用实际@故事板画面、@本段人物多视图和@必要道具图；不得引用任何场景类参考或声音参考。根据内容选择5到15秒，不默认拉满。连续写动作、必要运镜、关键台词原句、听者反应、环境声和一到两条必要约束。内部先做动作常识、空间边界、视线和关键台词覆盖检查；故事板不支持的空间变化就先拆段或重做故事板，不输出检查表。', render: r => r.markdown },
  final: { phase: '终检', label: '终检导演', schema: FINAL_SCHEMA, prompt: '你是终检导演。输出09-终检报告.md。检查核心冲突、反转伏笔、故事板动作起点、横屏构图、唯一主光、角色道具连续性、关键台词逐句覆盖、动作常识和空间边界因果。逐项写已通过、问题位置、影响和最小修改，不重写原文件。', render: r => r.markdown },
}

const job = jobs[mode]
if (!job) return { report: '未知模式。可用模式：brief、script、review、design、storyboard、storyboardImage、seedance、final。', mode }
phase(job.phase)
const result = await agent(job.prompt + '\n\n' + context, { label: job.label, schema: job.schema })
return { report: result ? job.render(result) : job.label + '没有返回结果。', result, mode }
