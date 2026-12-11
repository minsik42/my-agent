# my-agent

개인 Claude Code 에이전트·스킬 모음. 지금은 MBTI(INFP) 공감 인스타 계정용.

| 경로 | 뭐 하는 것 |
|---|---|
| `agents/comment-miner.md` | 댓글 정리 → `insights.md` |
| `agents/infp-topic.md` | INFP 주제 후보 뽑기 |
| `skills/mbti/` | 댓글 정리 → 주제 → 컷툰 콘티 → ChatGPT 이미지 프롬프트 → 캡션·해시태그 → 기록까지 한 번에 (`/mbti`, `/mbti enfp`) |
| `workflows/mbti-carousel.md` | 위 흐름의 단계별 입력·출력·도구·완료 기준 |

## 다른 PC에서 쓰기

```powershell
git clone https://github.com/minsik42/my-agent.git
New-Item -ItemType Directory -Force "$HOME\.claude\agents", "$HOME\.claude\skills" | Out-Null
Copy-Item my-agent\agents\*.md "$HOME\.claude\agents\" -Force
Copy-Item my-agent\skills\mbti "$HOME\.claude\skills\" -Recurse -Force
```

- 에이전트 안의 작업 폴더는 `~/infp-ig/`로 적혀 있음. PC마다 경로가 다르면 `agents/*.md`와 `skills/mbti/types/infp.md`의 `작업 폴더`를 고쳐 쓰기.
- 만화 이미지는 ChatGPT에서 만든다. 스킬은 `gpt-prompt.md`(붙여 넣을 프롬프트)까지만 쓴다.
- 이 저장소는 공개(public)라서 댓글 원본·개인정보는 올리지 않는다.
