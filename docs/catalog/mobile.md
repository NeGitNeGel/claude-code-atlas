# Mobile apps

<sub>Generated from `catalog/catalog.yaml` · last reviewed 2026-12-22 · [how verdicts are decided](../decision-framework.md)</sub>

| Tool | Verdict | Kind | Context cost | Writes to |
| --- | --- | --- | --- | --- |
| [Expo](#expo) | 🟢 core | plugin | medium | none |
| [Android skills](#android-skills) | 🔵 recommended | plugin | low | none |
| [app-store-review](#app-store-review) | 🔵 recommended | skill | low | none |
| [Dart skills](#dart-skills) | 🔵 recommended | skill | low | none |
| [react-native-skills (Vercel)](#react-native-skills-vercel) | 🔵 recommended | skill | low | own folder |
| [SwiftUI Pro (Paul Hudson)](#swiftui-pro-paul-hudson) | 🔵 recommended | skill | low | none |
| [ASO skills](#aso-skills) | 🟡 situational | plugin | low | none |
| [Callstack React Native skills](#callstack-react-native-skills) | 🟡 situational | plugin | low | none |
| [Firebase](#firebase) | 🟡 situational | plugin | medium | none |
| [iOS Simulator skill](#ios-simulator-skill) | 🟡 situational | skill | low | none |
| [SwiftUI Expert (Antoine van der Lee)](#swiftui-expert-antoine-van-der-lee) | 🟡 situational | skill | low | none |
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

### Android skills

🔵 recommended · plugin · official vendor (Google (Android)) · ★ 11.1k (2026-12)

44 official Android skills: Compose, Navigation, edge-to-edge, Gradle plugin upgrades, profiling, ANRs and security.

| | |
| --- | --- |
| Use when | Native Android projects. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Apache 2.0. |
| Source | <https://github.com/android/skills> |

```text
/plugin marketplace add android/skills
/plugin install android-skills@android-skills
```

<sub>Evidence: [1](https://github.com/android/skills)</sub>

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

### Dart skills

🔵 recommended · skill · official vendor (Dart team (Google)) · ★ 575 (2026-12)

Official Dart tasks: unit tests, mocks, coverage, static analysis, FFI and dependency conflicts.

| | |
| --- | --- |
| Use when | Dart or Flutter projects. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | BSD 3-Clause. |
| Source | <https://github.com/dart-lang/skills> |

```text
npx skills add dart-lang/skills -a claude-code
```

<sub>Evidence: [1](https://github.com/dart-lang/skills)</sub>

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

### SwiftUI Pro (Paul Hudson)

🔵 recommended · skill · community (Paul Hudson) · ★ 6.8k (2026-12)

Reviews and writes SwiftUI with modern APIs, correct data flow, accessibility and performance.

| | |
| --- | --- |
| Use when | SwiftUI apps. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | swiftui-expert |
| Notes | MIT. |
| Source | <https://github.com/twostraws/SwiftUI-Agent-Skill> |

```text
/plugin marketplace add twostraws/SwiftUI-Agent-Skill
/plugin install swiftui-pro@swiftui-agent-skill
```

<sub>Evidence: [1](https://github.com/twostraws/SwiftUI-Agent-Skill)</sub>

### ASO skills

🟡 situational · plugin · community (Appeeky) · ★ 2.4k (2026-12)

40 App Store and Google Play skills: listing audits, keywords, icons, Apple Search Ads and rejection recovery.

| | |
| --- | --- |
| Use when | Publishing or growing a mobile app. |
| Context cost | low |
| Writes to | none |
| Paid | optional |
| Needs your own machine | no |
| Notes | From the maker of the Appeeky data service. MIT. |
| Source | <https://github.com/appeeky/aso-skills> |

```text
npx skills add appeeky/aso-skills --skill aso-audit -a claude-code
```

<sub>Evidence: [1](https://github.com/appeeky/aso-skills)</sub>

### Callstack React Native skills

🟡 situational · plugin · official vendor (Callstack) · ★ 1.7k (2026-12)

React Native performance, upgrades, brownfield migration, navigation and testing.

| | |
| --- | --- |
| Use when | Upgrading React Native, profiling it or adding it to a native app. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Notes | Complements react-native-skills, which covers day-to-day coding rules. MIT. |
| Source | <https://github.com/callstackincubator/agent-skills> |

```text
/plugin marketplace add callstackincubator/agent-skills
/plugin install building-react-native-apps@callstack-agent-skills
```

<sub>Evidence: [1](https://github.com/callstackincubator/agent-skills)</sub>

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

### iOS Simulator skill

🟡 situational · skill · community (Conor Luddy) · ★ 1.4k (2026-12)

Builds, runs and drives apps in the iOS Simulator with trimmed output.

| | |
| --- | --- |
| Use when | iOS work on a Mac when XcodeBuildMCP's always-loaded tools are too much. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | yes |
| Requires | macOS, Xcode |
| Conflicts with | xcodebuildmcp |
| Notes | MIT. |
| Source | <https://github.com/conorluddy/ios-simulator-skill> |

```text
/plugin marketplace add conorluddy/ios-simulator-skill
/plugin install ios-simulator-skill@conorluddy
```

<sub>Evidence: [1](https://github.com/conorluddy/ios-simulator-skill)</sub>

### SwiftUI Expert (Antoine van der Lee)

🟡 situational · skill · community (Antoine van der Lee) · ★ 4.0k (2026-12)

SwiftUI state management, view composition, performance and current API guidance.

| | |
| --- | --- |
| Use when | SwiftUI apps, as an alternative to SwiftUI Pro. |
| Context cost | low |
| Writes to | none |
| Paid | no |
| Needs your own machine | no |
| Conflicts with | swiftui-pro |
| Notes | MIT. |
| Source | <https://github.com/AvdLee/SwiftUI-Agent-Skill> |

```text
/plugin marketplace add AvdLee/SwiftUI-Agent-Skill
/plugin install swiftui-expert@swiftui-expert-skill
```

<sub>Evidence: [1](https://github.com/AvdLee/SwiftUI-Agent-Skill)</sub>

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
| Conflicts with | ios-simulator-skill |
| Source | <https://github.com/getsentry/XcodeBuildMCP> |

```text
# see the repo; ships its own skill
```

<sub>Evidence: [1](https://raw.githubusercontent.com/getsentry/XcodeBuildMCP/main/skills/xcodebuildmcp/SKILL.md)</sub>
