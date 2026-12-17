# Mobile apps

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-17 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Expo](#expo) | 🟢 core | plugin | medium | none |
| [app-store-review](#app-store-review) | 🔵 recommended | skill | low | none |
| [react-native-skills (Vercel)](#react-native-skills-vercel) | 🔵 recommended | skill | low | own folder |
| [Firebase](#firebase) | 🟡 situational | plugin | medium | none |
| [XcodeBuildMCP](#xcodebuildmcp) | 🟡 situational | mcp | medium | none |

### Expo

🟢 core · plugin · official vendor (Expo)

Expo skills and the Expo MCP in one install — build, upgrade, web-to-native, native modules, EAS build/update/submit.

| | |
| --- | --- |
| Use when | Every Expo / React Native app. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Notes | Sign in with /mcp → expo. EAS Build and TestFlight are paid steps; local builds are free; iOS needs a Mac. |
| Source | <https://github.com/expo/skills> |

```text
/plugin install expo@claude-plugins-official
# local device features: npx expo install expo-mcp --dev, then EXPO_UNSTABLE_MCP_SERVER=1 npx expo start
```

<sub>Evidence: [1](https://docs.expo.dev/agents/claude) · [2](https://raw.githubusercontent.com/expo/skills/HEAD/README.md)</sub>

### app-store-review

🔵 recommended · skill · community (ElxMaj (maj-labs))

Read-only audit of an iOS project against App Review; detects Xcode, Expo, React Native and Flutter; drafts rejection replies.

| | |
| --- | --- |
| Use when | Before every iOS submission, or after a rejection. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/ElxMaj/app-store-review-skill> |

```text
npx skills add ElxMaj/app-store-review-skill
```

<sub>Evidence: [1](https://tessl.io/registry/maj-labs/app-store-review)</sub>

### react-native-skills (Vercel)

🔵 recommended · skill · official vendor (Vercel)

React Native best practices.

| | |
| --- | --- |
| Use when | React Native apps. |
| Context cost | low |
| Writes to | own folder |
| Paid | no |
| Needs your own machine | no |
| Source | <https://github.com/vercel-labs/agent-skills> |

```text
npx skills add vercel-labs/agent-skills
```

<sub>Evidence: [1](https://github.com/vercel-labs/agent-skills)</sub>

### Firebase

🟡 situational · plugin · official vendor (Google)

Manage a Firebase project.

| | |
| --- | --- |
| Use when | The app's backend is Firebase. |
| Context cost | medium |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Source | <https://github.com/anthropics/claude-plugins-official> |

```text
/plugin install firebase@claude-plugins-official
```

<sub>Evidence: [1](https://designrevision.com/blog/official-claude-code-plugins.md)</sub>

### XcodeBuildMCP

🟡 situational · mcp · official vendor (Sentry)

Build, test, run, debug and UI-automate iOS/macOS apps instead of raw xcodebuild.

| | |
| --- | --- |
| Use when | Native iOS or macOS apps. |
| Context cost | medium |
| Writes to | none |
| Paid | no |
| Needs your own machine | yes |
| Requires | macOS with Xcode |
| Source | <https://github.com/getsentry/XcodeBuildMCP> |

```text
# see the repo; ships its own skill
```

<sub>Evidence: [1](https://raw.githubusercontent.com/getsentry/XcodeBuildMCP/main/skills/xcodebuildmcp/SKILL.md)</sub>
