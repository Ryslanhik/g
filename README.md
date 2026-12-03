# Удалённые тесты приложения: Android + iOS через GitHub Actions

Это не виртуальная машина на телефоне, а готовый CI-набор. GitHub сам поднимает:

- **Android** — Ubuntu, эмулятор Pixel 7 (API 34), Appium + UiAutomator2.
- **iOS** — macOS, iOS Simulator, Appium + XCUITest.

Скриншоты и логи сохраняются в артефактах запуска.

## Важное ограничение

IPA **нельзя** поставить в iOS Simulator — симулятор принимает только `.app`, собранный из исходников Xcode. Поэтому для iOS workflow сам собирает приложение из проекта по схеме (без подписи). Для настоящего iPhone нужны платные облачные сервисы (BrowserStack/LambdaTest) — тут их нет.

## Как запустить

1. Скопируй всю папку `AppiumRemoteTests` в корень своего git-репозитория (вместе со скрытой папкой `.github`).
2. Положи APK в репозиторий, например в `app/build/outputs/apk/debug/app-debug.apk`.
3. В репозитории: **Settings → Secrets and variables → Actions → Variables** создай переменные:

   - `ANDROID_APK_PATH` — путь к APK (по умолчанию как выше).
   - `ANDROID_PACKAGE` — пакет приложения, необязательно (Appium прочитает из APK сам).
   - `BUILD_ANDROID` — `true`, если APK надо собирать командой `./gradlew :app:assembleDebug`.
   - `IOS_SCHEME` — схема Xcode, например `MyApp`.
   - `IOS_WORKSPACE` — например `App.xcworkspace`, если есть workspace.
   - `IOS_PROJECT` — например `App.xcodeproj`, если проекта нет в workspace.

4. Запусти **Actions → Appium · Android + iOS → Run workflow** (можно переопределить пути прямо при запуске) или просто сделай `push` в `main`/`master`.
5. После завершения открой **Artifacts → android-screenshots / ios-screenshots**.

## Появится ли APK после запуска?

Сам по себе workflow APK не создаёт — он **тестирует готовое приложение**.

- Если APK уже лежит в репозитории — он просто используется для теста.
- Если в репозитории есть Android-исходники и включена переменная `BUILD_ANDROID=true`, GitHub соберёт `app-debug.apk` и выложит его в **Artifacts → app-debug-apk**.
- Если нет ни APK, ни исходников — ничего не появится: этому набору нечего тестировать.

То есть «сделать APK из ничего» этот workflow не может — нужен проект приложения или готовый APK.

## Что внутри

- `.github/workflows/appium.yml` — два задания: Android и iOS.
- `tests/test_android.py`, `tests/test_ios.py` — дымовые тесты: запуск, размер экрана, XML-дерево, скриншот.
- `tests/appium_driver.py` — настройка драйверов.

## Добавить свои тесты

Открой `tests/test_android.py` или `tests/test_ios.py` и добавь обычные шаги Appium:

```python
driver.find_element("accessibility id", "login").click()
```

или для Android:

```python
driver.find_element("id", "com.example.app:id/button").click()
```

Скриншоты автоматически идут в `screenshots/`.

## Если что-то не работает

- **APK not found** — проверь `ANDROID_APK_PATH` или включи `BUILD_ANDROID=true`.
- **No .app built** — проверь `IOS_SCHEME` и `IOS_WORKSPACE`/`IOS_PROJECT`. Схема должна быть.shared scheme для симулятора.
- **iOS драйвер не стартует** — на macOS-раннере должен быть Xcode; обычно он уже стоит. Иногда помогает `sudo xcode-select -s /Applications/Xcode.app`.
- Бесплатные минуты macOS в приватном репозитории ограничены; для публичного репозитория Actions бесплатны.
