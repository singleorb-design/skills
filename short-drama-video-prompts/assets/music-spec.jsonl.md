# 时间线音乐规格

音乐是时间线层，不是烘焙进每个生成镜头的默认底乐。只有已接受的故事或导演材料赋予音乐
明确戏剧职责时，才创建记录。

文件第一行是 `sources` 声明：每个上游快照在这里写一次。来源键名短小、全小写，
由产物文件名派生，并在本文件内保持稳定且唯一。

```jsonl
{"record_type":"sources","schema_version":"1.0.0","sources":{"screenplay":{"owner":"short-drama-write","artifact":"剧集/EP001/screenplay.md","hash":"<sha256>"}}}
```

其后每条记录通过来源键名引用对应快照：

```json
{"music_id":"MUS-EP001-01","scope":{"episode_id":"EP001","start_seconds":0,"end_seconds":12},"source_refs":[{"src":"screenplay","record_id":"EP001-SC001"}],"narrative_function":"<观众感受如何变化，以及为何不能仅靠画面或表演完成>","prompt":"<与供应商无关的风格、情绪、配器、能量与场景描述，必须使用中文>","mode":"instrumental | song","lyrics":null,"mix_intent":{"entry":"<相对画面或台词的进入位置>","exit":"<相对退出位置或转场>","duck_under_dialogue":true,"loop":false},"status":"candidate"}
```

- `source_refs` 通过 `src` 记录其指向的记录或字段；快照的 `owner`、`artifact` 和 `hash`
  存在首行中同名的来源条目里。
- `scope` 是已接受的时间线区间，不承诺供应商可以精确生成该时长。
- `prompt` 只描述音乐意图，且必须使用中文；不写模型名、接口字段、模仿某位艺术家、
  远端任务标识或凭据。
- `song` 需要创作者拥有或获得授权的 `lyrics`；`instrumental` 不带歌词。不得要求供应商
  静默改写已接受歌词。
- `mix_intent` 是剪辑交接信息。生产生成源音轨；精确的淡入淡出、压低人声和落点仍归剪辑负责。
