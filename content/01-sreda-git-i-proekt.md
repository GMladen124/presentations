# Част 1: локалната среда, Git и проектът

**Формат.** Всеки слайд има: заглавие, ред `track:` (на кого се показва), съдържание (екранът) и бележки (само за лектора).

- `track: all`: всички
- `track: python`: само път Python (Flask), шаблон `flask-starter`
- `track: node`: само път Node.js (Express), шаблон `express-starter`

Изборът на път се прави на слайда „Избери шаблон“ (глава C) и сайтът го помни. Целият отбор избира един и същ път.
Claude Code е във втората презентация.

Връзки:
- Python: https://github.com/GMladen18/flask-starter
- Node.js: https://github.com/GMladen18/express-starter
- От нулата: https://github.com/GMladen18/claude-code-starter

---

# Глава A: Основите

## A1. Добре дошли
`track: all`

**Настройваме компютъра за работа и пускаме проекта на отбора.**

- Основите: терминал и VS Code
- Git и GitHub: машината на времето на отбора
- Пътят на отбора: Python или Node.js
- Проектът на твоя компютър: fork, clone, стартиране и обиколка

**Цел:** работещо приложение на твоя компютър, свързано с GitHub.

> **Бележки:** Представи се. Никой не трябва да знае програмиране предварително. Инсталациите понякога
> засичат и това е нормално: затова сме тук заедно. Лаптопите отворени и заредени. Разделете се на отбори
> по 3 още сега: изборът на път (глава C) е общ за отбора. Claude Code, AI помощникът, идва във втората
> презентация. Сайтът остава и след обучението: в режим „четене“ всеки може да мине стъпките сам.

---

## A2. Терминалът не е страшен
`track: all`

**Терминалът (terminal) е прозорец, в който пишеш команди вместо да кликаш с мишката. Отвори го сега.**

```demo
title: Windows
prompt: PS C:\Users\maria>
keys: Win
search: PowerShell
keys: Enter
open: Windows PowerShell
```

```demo
title: Mac
prompt: maria@mac ~ %
keys: Cmd + Space
search: Terminal
keys: Enter
open: Terminal
```

```demo
title: Linux
prompt: maria@ubuntu:~$
keys: Ctrl + Alt + T
open: Terminal
```

**Цел:** терминалът е отворен на твоя компютър.

> **Бележки:** Отвори терминал на голям екран и го направи пред всички. На Windows може да излезе и
> „Terminal“ вместо „PowerShell“: и двете стават. Комбинацията `Ctrl + Alt + T` е за Ubuntu и
> подобните; на друг Linux потърси „Terminal“ в менюто. Изчакай всички да имат отворен терминал,
> преди да продължиш.

---

## A2б. Първата команда
`track: all`

**Командата е ред текст. Пишеш я точно както е дадена и натискаш Enter.**

```demo
title: Къде съм?
prompt: $
type: pwd
output: /Users/maria | папката, в която „стои“ терминалът
```

```demo
title: Спри командата
prompt: $
type: ping google.com
output: 64 bytes from google.com: time=21 ms
output: 64 bytes from google.com: time=20 ms
output: 64 bytes from google.com: time=22 ms
keys: Ctrl + C | и на Mac (не Cmd)
output: ^C | командата спря, пишеш отново
```

- Мишката не мести курсора: местиш се със стрелките `←` `→`
- Поставяне: `Ctrl + V` на Windows, `Cmd + V` на Mac, `Ctrl + Shift + V` на Linux

**Цел:** пускаш команда и знаеш как да я спреш.

> **Бележки:** Напиши `pwd` на живо: работи навсякъде, и в PowerShell (там показва `C:\Users\...`).
> После `ping google.com` и го спри с `Ctrl + C`. На Windows `ping` спира сам след 4 реда, затова
> покажи `ping -t google.com`. Кажи, че `Ctrl + C` е „аварийната спирачка“: ако нещо виси, натисни го.

---

## A3. Златното правило: нов терминал
`track: all`

**След всяка инсталация затвори терминала и отвори нов. Чак новият „знае“ за програмата.**

```demo
title: Инсталираш Git
prompt: PS C:\Users\maria>
type: winget install --id Git.Git -e --source winget
output: Successfully installed | Git е инсталиран
type: git --version
output: git : The term 'git' is not recognized | старият терминал не го вижда
close: терминала | във VS Code: кошчето 🗑
open: Терминал | нов, празен
type: git --version
output: git version 2.47.1.windows.1 | работи
```

- На Mac и Linux грешката е `command not found`: същото е
- Нов терминал не помогна? Затвори и отвори **целия VS Code**

**Цел:** когато терминалът „не намира“ нова програма, знаеш какво да направиш.

> **Бележки:** Това е причината за повечето проблеми при инсталиране: терминалът „научава“ за нова
> програма чак когато се отвори наново. VS Code понякога помни старите настройки, докато не се
> рестартира изцяло. Накарай залата да каже правилото на глас веднъж: „инсталирах, значи нов терминал“.

---

## A4. Какво е IDE?
`track: all`

**IDE (Integrated Development Environment) е редактор за код със суперсили. Ние ползваме VS Code: безплатен, за Windows, Mac и Linux.**

```ide
title: app.py — my-project — VS Code
explorer: Цялата папка на проекта отляво | не само един файл, като в Notepad
code: Оцветен код | лесно се чете
error: Подчертава грешките | още докато пишеш
terminal: Терминалът е вътре | не търсиш друг прозорец
extensions: Разширения (extensions) | добавят помощ за всеки език
```

**Цел:** знаеш защо пишем код във VS Code, а не в Notepad.

> **Бележки:** Сравнение: Notepad е лист хартия, IDE е работилница, в която всички инструменти са на
> стената. VS Code е най-популярният редактор в света. Ако някой вече ползва друг (PyCharm, WebStorm,
> Cursor), може, но инструкциите са за VS Code.

---

## A5. Инсталиране на VS Code
`track: all`

**Свали го от сайта и го инсталирай.**

[![](/static/img/vscode.png) code.visualstudio.com](https://code.visualstudio.com/download)

- **Windows:** в инсталатора отметни **„Add to PATH“**
- **Mac:** премести Visual Studio Code в *Applications* и го отвори. Натисни `Cmd + Shift + P` и избери **Shell Command: Install 'code' command in PATH**

**Цел:** в нов терминал `code --version` показва номер на версия.

> **Бележки:** "Add to PATH" позволява командата `code .`, която отваря текущата папка във VS Code. На Mac
> тази стъпка е ръчна (Shell Command), много хора я пропускат: провери на всички. Ако `code --version`
> не работи, не е фатално: папка се отваря и от менюто File → Open Folder.

---

## A6. VS Code за 2 минути
`track: all`

**Пет неща, които ползваш всеки ден. На Mac вместо Ctrl натискаш Cmd.**

```ide
title: app.py — my-project — VS Code
explorer: Отвори папката на проекта | File → Open Folder
terminal: Терминалът | View → Terminal, бутонът + отваря още един
code: Запиши файла | `Ctrl + S`
palette: Намери всяка команда | `Ctrl + Shift + P`
extensions: Разширения | иконата с квадратчетата вляво
```

**Цел:** от сега нататък пишеш командите в терминала на VS Code.

> **Бележки:** Покажи всяко нещо на живо. Терминалът във VS Code винаги стои в отворената папка: това
> спестява много `cd`. На Windows той е PowerShell по подразбиране, точно какъвто ни трябва. Бърз
> клавиш за терминала: ``Ctrl + ` `` (и на Mac е Ctrl). По желание: езиков пакет на български
> (Extensions → "Bulgarian Language Pack"), но командите и инструкциите в мрежата са на английски.

---

# Глава B: Git и GitHub

## B1. Защо Git? Машина на времето
`track: all`

**Git пази всяка версия на проекта като точка за запазване (save point) в игра.**

<div class="slide-compare" markdown>
<div class="slide-compare-no" markdown>
### Без Git

- `проект_final.zip`
- `проект_final_2.zip`
- `проект_НАИСТИНА_final.zip`
</div>

<div class="slide-compare-yes" markdown>
### С Git

- всяка версия е **запис (commit)**
- виждаш **какво**, **кой** и **кога** е променил
- връщаш се назад, когато нещо се счупи
- целият отбор работи по един проект, без да си пречи
</div>
</div>

**Цел:** знаеш защо всяка промяна в проекта се записва в Git.

> **Бележки:** Попитай кой е губил работа или се е чудил "коя е последната версия?". Save points в игра:
> можеш да пробваш нещо рисковано, защото знаеш, че можеш да се върнеш.

---

## B2. Git ≠ GitHub
`track: all`

**Git и GitHub звучат еднакво, но са две различни неща, които работят заедно.**

<div class="slide-flow" markdown>
<div class="slide-flow-place" markdown>
![](/static/img/git.png)

### Git

Програма на твоя компютър. Пази историята. Работи и без интернет.
</div>

<div class="slide-flow-arrow" markdown>
**push**

качваш; с **pull** сваляш
</div>

<div class="slide-flow-place" markdown>
![](/static/img/github.svg)

### GitHub

Сайт в интернет. Общото копие на отбора.
</div>
</div>

**Цел:** `gh` (GitHub CLI) е мостът: с него терминалът, а по-късно и Claude, говори с GitHub.

> **Бележки:** Честа обърквация: мислят, че са едно и също. Git работи и без интернет. GitHub е мястото,
> където отборът се среща.

---

## B3. Инсталиране на Git
`track: all`

**Свали Git от сайта или го инсталирай с една команда.**

[![](/static/img/git.png) git-scm.com/downloads](https://git-scm.com/downloads)

<div class="slide-options" markdown>
**Windows**

```
winget install --id Git.Git -e --source winget
```

**Mac**

```
brew install git
```

**Linux**

```
sudo apt install git
```
</div>

**Цел:** в нов терминал `git --version` показва номер на версия.

> **Бележки:** Git for Windows е задължителен и за Claude Code на Windows, не го пропускайте. С
> инсталатора от сайта: *Next* на всеки екран, нищо не се променя. `winget` го има на Windows 11 и на
> обновен Windows 10; ако го няма, ползвайте бутона към сайта. На Mac `brew` (Homebrew) се инсталира
> от brew.sh; без него: `git --version` предлага developer tools, които отнемат 5-10 минути. Докато чакат, нека си направят акаунт в GitHub. GitHub е сайтът, където отборът споделя
> версиите.

---

## B4. GitHub и програмата `gh`
`track: all`

**GitHub е сайтът, където отборът споделя проекта. Първо си направи безплатен акаунт, после инсталирай `gh`.**

<div class="slide-steps" markdown>
<div class="slide-step" markdown>
### Акаунт

[![](/static/img/github.svg) github.com/signup](https://github.com/signup)
</div>
<div class="slide-step" markdown>
### Програмата `gh`

[![](/static/img/github.svg) cli.github.com](https://cli.github.com)

<div class="slide-options" markdown>
**Windows**

```
winget install --id GitHub.cli
```

**Mac**

```
brew install gh
```

**Linux**

```
sudo apt install gh
```
</div>
</div>
</div>

**Цел:** имаш акаунт в GitHub и в нов терминал `gh --version` показва номер на версия.

> **Бележки:** `gh` позволява на Claude да изпраща работата ви в GitHub (pull requests). Името в GitHub
> да е разпознаваемо: съотборниците ще го виждат. Акаунтът се прави на github.com → *Sign up*, с имейл,
> до който имат достъп (идва код за потвърждение). На по-стари Ubuntu `apt install gh` може да не
> намери пакета: тогава по стъпките на cli.github.com.

---

## B4б. Вход в GitHub: `gh auth login`
`track: all`

**Една команда свързва терминала с твоя акаунт. На всеки въпрос избираш със стрелките и натискаш Enter.**

```demo
title: Вход в GitHub
prompt: $
type: gh auth login
output: ? Where do you use GitHub? GitHub.com
keys: Enter | избираш GitHub.com
output: ? What is your preferred protocol for Git operations? HTTPS
keys: Enter | избираш HTTPS
output: ? Authenticate Git with your GitHub credentials? Yes
keys: Enter | избираш Yes
output: ? How would you like to authenticate GitHub CLI? Login with a web browser
keys: Enter | избираш вход през браузъра
output: ! First copy your one-time code: 1A2B-3C4D | препиши кода
keys: Enter | отваря се браузърът, поставяш кода там
output: ✓ Logged in as maria | готово
```

**Цел:** `gh auth status` казва *Logged in to github.com*.

> **Бележки:** Ако браузърът не се отвори сам: github.com/login/device и там се поставя кодът. В
> браузъра трябва да са влезли в своя акаунт. Ако някой избере грешно, `Ctrl + C` и командата
> отначало. На Windows въпросите са същите.

---

## B4в. Git: кой си ти
`track: all`

**Git подписва всяка промяна с име и имейл. Кажи му ги веднъж: имейлът е същият като в GitHub.**

<div class="slide-options" markdown>
**Името ти**

```
git config --global user.name "Мария Иванова"
```

**Имейлът от GitHub**

```
git config --global user.email "maria@example.com"
```
</div>

**Цел:** `git config --global user.email` показва имейла от GitHub.

> **Бележки:** `gh auth login` не прави това. Без него първото записване (`/save`) спира с „Author
> identity unknown“ (често на Windows) или минава с име като `maria@MacBook.local` и GitHub не го свързва
> с акаунта. Кавичките остават, името може и на кирилица. Имейлът трябва да е същият, с който е
> акаунтът в GitHub (github.com → Settings → Emails). Прави се веднъж за компютъра, не за всеки проект.

---

## B5. Речник (1/2)
`track: all`

**Думите, които ще чуваш всеки ден. Не ги учи наизуст: тук са, когато ти трябват.**

<div class="slide-words" markdown>
<div class="slide-word" markdown>
### repository

**хранилище (repo):** папката на проекта с цялата история

тетрадка с всички версии
</div>

<div class="slide-word" markdown>
### commit

**запис:** една запазена версия с кратко описание

save point в игра
</div>

<div class="slide-word" markdown>
### branch

**клон:** отделна линия на работа

чернова до чистовия вариант
</div>

<div class="slide-word" markdown>
### main

**главният клон:** завършената версия на отбора

чистовият вариант
</div>
</div>

> **Бележки:** Нарисувай на дъската една линия (main) и отклонение (branch), което после се връща. Не
> очаквай да запомнят всичко сега: думите се повтарят в целия курс и са тук, на сайта.

---

## B6. Речник (2/2)
`track: all`

**Как работата пътува между теб, отбора и GitHub.**

<div class="slide-words" markdown>
<div class="slide-word" markdown>
### fork

**копие в GitHub:** чуждо хранилище, което става твое

ксерокопие на учебника, в което пишеш
</div>

<div class="slide-word" markdown>
### clone

**копие на компютъра:** сваляш хранилището от GitHub

сваляш учебника вкъщи
</div>

<div class="slide-word" markdown>
### push / pull

**изпращаш / взимаш:** промените отиват в GitHub или идват от него

качваш / сваляш
</div>

<div class="slide-word" markdown>
### pull request

**заявка за сливане (PR):** „моля, добавете работата ми в main“

предаваш домашно за проверка
</div>

<div class="slide-word" markdown>
### merge

**сливане:** работата влиза в main

домашното е прието
</div>

<div class="slide-word" markdown>
### conflict

**конфликт:** двама са променили едно и също място

двама редактират едно изречение
</div>
</div>

> **Бележки:** Pull request е най-важната дума в работата на отбора. PR е разговор: съотборникът може да одобри или да
> поиска промени. Fork и clone ги правим след малко; pull request-ите идват с Claude във втората част.

---

# Глава C: Избери път

## C1. Избери шаблон
`track: all`

**Целият отбор избира един път. Python и Node.js правят едно и също: сайт с база данни, същите команди за Claude, същата работа в отбор. Разликата е езикът.**

<div class="slide-choices" markdown>
<div class="slide-choice" markdown>
![](/static/img/python.svg)

### Python

- Най-четимият код, учите го и в училище
- Инсталираш **uv**
- База данни: SQLite с чист SQL

[Избирам Python](?track=python)

[GMladen18/flask-starter](https://github.com/GMladen18/flask-starter)
</div>
<div class="slide-choice" markdown>
![](/static/img/nodejs.svg)

### Node.js

- Един език навсякъде: JavaScript и в браузъра, и на сървъра
- Инсталираш **Node.js**
- База данни: SQLite през Prisma

[Избирам Node.js](?track=node)

[GMladen18/express-starter](https://github.com/GMladen18/express-starter)
</div>
<div class="slide-choice slide-choice-extra" markdown>
![](/static/img/blank.svg)

### От нулата

- По желание: празен проект, сам решаваш всичко с Claude
- Без готовите `/new-project`, `/next`, `/save`
- **Use this template** вместо fork

[GMladen18/claude-code-starter](https://github.com/GMladen18/claude-code-starter)
</div>
</div>

**Цел:** отборът е избрал един път.

> **Бележки:** Изборът е за целия отбор, защото отборът има един общ проект (един fork). Дай им 3 минути
> да решат. Ако имат дизайнер, който иска много анимации: и двата пътя могат еднакво, дизайнът е в
> HTML/CSS/JavaScript и при двата. Python шаблонът е с Flask, Node.js шаблонът е с Express.
> „От нулата“ е само за напреднали или за лични експерименти: курсът е построен около двата шаблона
> (уменията, тестовете и работата в отбор са в тях), не отделяй време на него. Който го избере: **Use
> this template** → **Create a new repository** → име → **Create repository**, после clone и File →
> Open Folder като останалите. Инсталира uv или Node.js само ако Claude му каже (във втората част),
> че трябват.

---

## C2. Python: инсталиране на uv
`track: python`

**uv инсталира Python вместо теб и стартира проекта. Не е нужно да инсталираш Python отделно.**

[![](/static/img/uv.svg) docs.astral.sh/uv](https://docs.astral.sh/uv/getting-started/installation/)

<div class="slide-options" markdown>
**Windows**

```
winget install --id=astral-sh.uv -e
```

**Mac**

```
brew install uv
```

**Linux**

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```
</div>

**Цел:** в нов терминал `uv --version` показва номер на версия.

> **Бележки:** Ако някой вече има Python, няма конфликт: uv си ползва своя. Без `winget` на Windows:
> в PowerShell `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
> (целият ред, иначе излиза грешка за „execution policy“). Без `brew` на Mac: командата за Linux
> работи и там. Ако `uv --version` казва „command not found“: нов терминал.

---

## C3. Python: разширение за VS Code
`track: python`

**Разширението Python от Microsoft оцветява кода и подчертава грешките. Инсталирай го от Extensions или с една команда.**

[![](/static/img/python.svg) marketplace.visualstudio.com](https://marketplace.visualstudio.com/items?itemName=ms-python.python)

<div class="slide-options" markdown>
**В терминала**

```
code --install-extension ms-python.python
```
</div>

**Цел:** `code --list-extensions` показва `ms-python.python`.

> **Бележки:** Във VS Code: Extensions (`Ctrl + Shift + X`) → търси *Python* → този от Microsoft →
> *Install*. Ако `code` не се намира: на Mac Shell Command от слайда за VS Code, после нов терминал.
> Ако VS Code пита „Select Python interpreter“ след отваряне на проекта: този в папката `.venv`
> (създава го uv при първото стартиране). Не е задължително за работа с Claude, но кодът се чете
> по-лесно.

---

## C3б. Python: Node.js за дизайнера
`track: python`

**Дизайнерът инсталира и Node.js: с него Claude търси вдъхновение в Awwwards. Трябва LTS версия, 22.13 или по-нова.**

[![](/static/img/nodejs.svg) nodejs.org/en/download](https://nodejs.org/en/download)

<div class="slide-options" markdown>
**Windows**

```
winget install OpenJS.NodeJS.LTS
```

**Mac**

```
brew install node
```
</div>

**Цел:** в нов терминал `node --version` показва 22.13 или повече.

> **Бележки:** Само за дизайнера на отбора; останалите могат да пропуснат. Проектът си остава на
> Python: Node.js е нужен само за добавката `awwwards` (`.mcp.json`) и по желание за прегледа в браузър
> (Playwright). Без него `/new-design` пак работи, но без търсенето в Awwwards, а `/mcp` показва
> *awwwards* като *failed*. Linux: бутона → *Linux* → командите оттам (през nvm); `apt` дава твърде
> стара версия. Без `brew` на Mac: LTS инсталатора (`.pkg`) от сайта. По-стара Node: LTS отново върху
> нея.

---

## C4. Node.js: инсталиране
`track: node`

**Node.js изпълнява JavaScript на компютъра, а с него идва npm. Трябва LTS версия, 22.13 или по-нова.**

<div class="slide-steps" markdown>
<div class="slide-step" markdown>
### Инсталирай

[![](/static/img/nodejs.svg) nodejs.org/en/download](https://nodejs.org/en/download)

<div class="slide-options" markdown>
**Windows**

```
winget install OpenJS.NodeJS.LTS
```

**Mac**

```
brew install node
```
</div>
</div>
<div class="slide-step" markdown>
### Windows: npm е блокиран?

Ако `npm` казва `running scripts is disabled`, пусни това в PowerShell, отговори `Y` и опитай пак:

```
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```
</div>
</div>

**Цел:** в нов терминал `node --version` показва 22.13 или повече, а `npm --version` показва номер.

> **Бележки:** Linux: бутона → *Linux* → командите оттам (през nvm); `apt` дава твърде стара версия.
> Без `brew` на Mac: LTS инсталатора (`.pkg`) от сайта. Ако някой има по-стара Node, нека инсталира
> LTS отново върху нея. Версия 22.13+ е нужна и за търсенето на вдъхновение от Awwwards (дизайнерът).
> Грешката с `npm.ps1` на Windows я вижда почти всеки: покажи я предварително.

---

## C5. Node.js: разширения за VS Code
`track: node`

**ESLint подчертава грешките в JavaScript, а Prettier подрежда кода красиво. Инсталирай ги от Extensions или с две команди.**

[![](/static/img/eslint.svg) ESLint](https://marketplace.visualstudio.com/items?itemName=dbaeumer.vscode-eslint)
[![](/static/img/prettier.svg) Prettier](https://marketplace.visualstudio.com/items?itemName=esbenp.prettier-vscode)

<div class="slide-options" markdown>
**В терминала**

```
code --install-extension dbaeumer.vscode-eslint
```

```
code --install-extension esbenp.prettier-vscode
```
</div>

**Цел:** `code --list-extensions` показва `dbaeumer.vscode-eslint` и `esbenp.prettier-vscode`.

> **Бележки:** Във VS Code: Extensions (`Ctrl + Shift + X`) → търси *ESLint* и *Prettier* → *Install*.
> Ако `code` не се намира: на Mac Shell Command от слайда за VS Code, после нов терминал. И без тях
> Claude подрежда кода сам (автоматичните проверки в проекта), но с тях и вие виждате грешките в
> редактора. По желание: разширението *Prisma* за оцветяване на `schema.prisma`.

---

# Глава D: Проектът

## D1. Fork и clone с две думи
`track: all`

**Шаблонът е на ментора и в него никой не пише. Всеки отбор работи в свое копие.**

<div class="slide-flow" markdown>
<div class="slide-flow-place slide-flow-locked" markdown>
![](/static/img/github.svg)

### Шаблонът

в GitHub, на ментора
</div>
<div class="slide-flow-arrow" markdown>
**fork**

само един от отбора
</div>
<div class="slide-flow-place" markdown>
![](/static/img/github.svg)

### Fork на отбора

в GitHub, ваш
</div>
<div class="slide-flow-arrow" markdown>
**clone**

всеки от отбора
</div>
<div class="slide-flow-place" markdown>
![](/static/img/laptop.svg)

### Твоят компютър

тук пишеш кода
</div>
</div>

**Цел:** знаеш, че fork е копие в GitHub (прави го един), а clone е копие на компютъра (прави го всеки).

> **Бележки:** fork = копие на шаблона в GitHub, което принадлежи на отбора; clone = копие на fork-а
> на компютъра. Клонове (branches) и pull requests вече са в речника; на практика ги правим във втората част. Сега ни трябва само да
> разберат, че шаблонът е мой и в него никой не пише: всеки отбор работи в своето копие.

---

## D2. Един от отбора: fork
`track: all`

**Само един от отбора прави fork. Останалите гледат на неговия екран.**

<div class="slide-shots" markdown>
<div class="slide-shot" markdown>
### Fork

Отвори шаблона на твоя път и натисни **Fork** горе вдясно:

- Python: [github.com/GMladen18/flask-starter](https://github.com/GMladen18/flask-starter)
- Node.js: [github.com/GMladen18/express-starter](https://github.com/GMladen18/express-starter)

![Бутонът Fork горе вдясно на страницата на шаблона](/static/img/screens/fork-1-button.png)
</div>
<div class="slide-shot" markdown>
### Create fork

*Owner*: ти. Името е по желание, напр. `our-recipe-app`. Натисни **Create fork**.

![Страницата Create a new fork: Owner, Repository name и бутонът Create fork](/static/img/screens/fork-2-create.png)
</div>
</div>

**Цел:** отборът има свой fork в GitHub.

> **Бележки:** Fork-ът е на един човек (собственика), но след поканата на следващия слайд всички в
> отбора пишат в него. Името на fork-а е името на проекта: нека е кратко, на латиница, с тирета.

---

## D2б. Във fork-а: Actions и съотборниците
`track: all`

**Веднага след fork-а собственикът прави още две неща. Без първото нищо не може да влезе в `main`.**

<div class="slide-shots" markdown>
<div class="slide-shot" markdown>
### Включи Actions

Раздел **Actions** → зеленият бутон **I understand my workflows, go ahead and enable them**.

![Раздел Actions във fork-а с бутона I understand my workflows, go ahead and enable them](/static/img/screens/fork-3-actions.png)
</div>
<div class="slide-shot" markdown>
### Покани отбора

**Settings → Collaborators → Add people**: съотборниците и ментора. Те приемат поканата от имейла си.

![Settings, Collaborators и бутонът Add people](/static/img/screens/fork-4-collaborators.png)
</div>
</div>

**Цел:** в Actions няма жълт надпис, а съотборниците са приели поканата.

> **Бележки:** Actions са автоматичните проверки на GitHub (пускат тестовете при всеки pull request);
> във fork са изключени по подразбиране. Нека всички проверят имейла си за поканата сега (или
> github.com/notifications). Проверка: в Actions вляво трябва да се вижда **tests**. Ако го няма (GitHub
> понякога не го разпознава при fork), във fork-а отвори `.github/workflows/tests.yml`, молива, добави в
> края ред `# check` и **Commit changes**: сега още може направо в `main`, защитата идва по-късно. Без
> **tests** pull request-ите остават заключени.

---

## D3. Всички: clone и отваряне във VS Code
`track: all`

**Всеки от отбора сваля fork-а на своя компютър и го отваря във VS Code.**

<div class="slide-shots" markdown>
<div class="slide-shot" markdown>
### Копирай адреса

Във **fork-а на отбора** (не в шаблона): зеленият бутон **Code** → копирай адреса. Не ползвай **Download ZIP**.

![Бутонът Code във fork-а, адресът HTTPS и иконката за копиране](/static/img/screens/clone-1-code.png)
</div>
<div class="slide-shot" markdown>
### Clone и отвори

В терминала на VS Code (``Ctrl + ` ``):

```
git clone <адрес>
```

```
code <име-на-fork-а>
```

Ако VS Code попита *Do you trust the authors?*: **Yes, I trust the authors**.
</div>
</div>

**Цел:** проектът е отворен във VS Code, в папката от `git clone`.

> **Бележки:** Провери адреса: трябва да съдържа името на fork-а, не `GMladen18/...` (на страницата на
> fork-а пише „forked from GMladen18/…“). Препоръчай една обща папка за проекти, напр. `Projects`
> (`cd Projects` преди `git clone`). Без `code`: **File → Open Folder** → папката. Download ZIP сваля
> файловете без Git и отборната работа не става. Новият прозорец на VS Code е „домът“ на проекта:
> от сега всичко правим в него.

---

## D4. Собственикът на fork-а: защитава `main`
`track: all`

**Веднъж, само собственикът: в терминала на VS Code, в папката на проекта.**

<div class="slide-options" markdown>
```
gh api repos/<име>/<fork>/rulesets --method POST --input .github/rulesets/protect-main.json
```

`<име>/<fork>` е краят на адреса на fork-а, напр. github.com/**ivan/our-recipe-app**.
</div>

<div class="slide-gate" markdown>
<div class="slide-gate-rule" markdown>
### Pull request

Промяната идва като предложение, не направо.
</div>
<div class="slide-gate-rule" markdown>
### Одобрение

Един съотборник я прочита и казва „да“.
</div>
<div class="slide-gate-rule" markdown>
### Тестове

Проверката **tests** е зелена.
</div>
<div class="slide-gate-main" markdown>
### main

Общата версия на отбора. Само така се влиза в нея.
</div>
</div>

**Цел:** във fork-а, в **Settings → Rules → Rulesets**, стои **Protect main**.

> **Бележки:** Така никой не чупи общата версия по погрешка, дори собственикът. Правилото още забранява
> force push и изтриване на `main`. Ако командата върне 404 или 403: провери `<име>/<fork>` (трябва да е
> fork-ът, не `GMladen18/...`) и че си влязъл с `gh auth login` като собственика. Ако някой работи сам,
> менторът е collaborator и одобрява. Ако правилото вече съществува, втори път не се пуска.

---

## D5. Нашият модел на работа
`track: all`

**Един fork на отбор. Всеки работи в свой клон (branch) и праща работата си в `main` с pull request.**

<div class="slide-flow" markdown>
<div class="slide-flow-place slide-flow-branches" markdown>
### Клоновете

- `student/ivan`
- `student/maria`
- `student/georgi`
</div>

<div class="slide-flow-arrow" markdown>
**pull request**

одобрение + тестове
</div>

<div class="slide-flow-place slide-flow-main" markdown>
### main

Завършената версия на отбора. Нищо не влиза директно.
</div>
</div>

**Цел:** всеки работи в своя клон; в `main` се влиза само през pull request.

> **Бележки:** Мини по стрелките бавно. Един fork на отбор. Всеки човек има СВОЙ клон. В `main` нищо не
> влиза директно: само през pull request, одобрен от съотборник и с минали тестове (това е защитата,
> която току-що включихме). Подобрения от шаблона се взимат с `/sync`.

---

## D6. Стартираме приложението
`track: python`

<div class="slide-run" markdown>
<div class="slide-options" markdown>
**1. Базата данни, само веднъж:**

```
uv run flask --app flask_template init-db
```

**2. Сайтът:**

```
uv run flask --app flask_template run --debug --port 8000
```
</div>
<div class="slide-run-result" markdown>
[![](/static/img/laptop.svg) localhost:8000](http://localhost:8000)

- В терминала пише `Running on http://127.0.0.1:8000`
- Спиране: `Ctrl + C`
- Остави сайта да върви. За други команди отвори **втори** терминал с **+**
</div>
</div>

**Цел:** сайтът на отбора се отваря на твоя компютър.

> **Бележки:** Всичко се пише в терминала на VS Code, в папката на проекта. Първото пускане сваля
> Python и Flask (около минута): нека изчакат. `localhost` значи „моят компютър“: сайтът не е в
> интернет. Напиши име във формата, за да видят, че се пази. Предупреди: `init-db` изтрива всички
> данни, затова не го пускаме току-така. Примерни данни: `uv run flask --app flask_template seed-db`.

---

## D6. Стартираме приложението
`track: node`

<div class="slide-run" markdown>
<div class="slide-options" markdown>
**1. Свали нужното:**

```
npm install
```

**2. Базата данни, само веднъж:**

```
npm run db:init
```

**3. Сайтът:**

```
npm run dev
```
</div>
<div class="slide-run-result" markdown>
[![](/static/img/laptop.svg) localhost:8000](http://localhost:8000)

- В терминала се появява адресът `http://localhost:8000`
- Спиране: `Ctrl + C`
- Остави сайта да върви. За други команди отвори **втори** терминал с **+**
</div>
</div>

**Цел:** сайтът на отбора се отваря на твоя компютър.

> **Бележки:** Всичко се пише в терминала на VS Code, в папката на проекта. `npm install` сваля
> Express, Prisma и останалото в `node_modules/` и създава файла `.env`. `npm run dev` рестартира сайта
> при всяка промяна. `localhost` значи „моят компютър“: сайтът не е в интернет. Напиши име във формата,
> за да видят, че се пази. `db:init` изтрива всички данни. Примерни данни: `npm run db:seed`; да
> разгледат базата: `npm run db:studio` (отваря се в браузъра).

---

## D7. Обиколка на проекта: ресторантът
`track: python`

**Проектът е като ресторант: всяка папка има своя работа. Кодът е в папката `flask_template/`.**

<div class="slide-tour" markdown>
- **Сервитьорът** `controllers/` пътищата: коя страница какво прави
- **Кухнята** `models/` цялата работа с базата данни (SQL)
- **Чиниите** `templates/` HTML страниците
- **Декорът** `static/` CSS, JavaScript, картинки
- **Рафтовете** `schema.sql` как изглежда базата данни
- **Витрината** `seed.py` примерни данни
- **Инспекторът** `tests/` автоматични проверки
- **Складът** `instance/` самата база данни: не се споделя
</div>

> **Бележки:** Отвори проекта във VS Code и мини през папките в Explorer. Сервитьорът приема поръчката
> (заявката), казва на кухнята какво да приготви, слага го в чиния и го носи. Инспекторът проверява, преди
> да излезе. `instance/` е различна при всеки и никога не отива в GitHub.

---

## D7. Обиколка на проекта: ресторантът
`track: node`

**Проектът е като ресторант: всяка папка има своя работа.**

<div class="slide-tour" markdown>
- **Сервитьорът** `src/controllers/` пътищата: коя страница какво прави
- **Кухнята** `src/models/` цялата работа с базата данни (Prisma)
- **Чиниите** `src/views/` HTML страниците (Nunjucks)
- **Декорът** `src/public/` CSS, JavaScript, картинки
- **Рафтовете** `prisma/schema.prisma` как изглежда базата данни
- **Витрината** `src/seed.js` примерни данни
- **Инспекторът** `tests/` автоматични проверки
- **Складът** `.env, prisma/dev.sqlite` настройки и базата: не се споделят
</div>

> **Бележки:** Отвори проекта във VS Code и мини през папките в Explorer. Сервитьорът приема поръчката
> (заявката), казва на кухнята какво да приготви, слага го в чиния и го носи. `node_modules/` е огромна,
> но не я пипаме: там `npm install` слага чуждите библиотеки. `package.json` е списъкът с инструментите и
> командите `npm run ...`. `.env` и базата са различни при всеки и
> никога не отиват в GitHub.

---

## D8. Пътят на една заявка (request)
`track: python`

**Пишеш име и натискаш бутона. Ето какво става за по-малко от секунда:**

<div class="slide-request" markdown>
1. **Браузърът** изпраща името на `/add`
1. **Controller** `controllers/hello.py` го получава
1. **Model** `models/messages.py` го записва в базата
1. **Controller** казва на браузъра: върни се на `/`
1. **Model** дава всички имена от базата
1. **Template** `templates/hello/index.html` прави от тях страница
1. **Браузърът** я показва
</div>

> **Бележки:** Отвори трите файла един до друг във VS Code. Те са кратки: прочети ги на глас. Това е
> еталонът: всяка нова функционалност изглежда по същия начин, с други имена. Не е нужно да разбират
> всеки ред, а само кой файл за какво отговаря.

---

## D8. Пътят на една заявка (request)
`track: node`

**Пишеш име и натискаш бутона. Ето какво става за по-малко от секунда:**

<div class="slide-request" markdown>
1. **Браузърът** изпраща името на `/add`
1. **Controller** `src/controllers/hello.js` го получава
1. **Model** `src/models/messages.js` го записва в базата
1. **Controller** казва на браузъра: върни се на `/`
1. **Model** дава всички имена от базата
1. **View** `src/views/hello/index.njk` прави от тях страница
1. **Браузърът** я показва
</div>

> **Бележки:** Отвори трите файла един до друг във VS Code. Те са кратки: прочети ги на глас. Prisma е
> "преводач": пишем JavaScript, той говори с базата вместо нас. Това е еталонът: всяка нова
> функционалност изглежда по същия начин, с други имена.

---

## D9. Ролите в отбора
`track: python`

**Трима в отбора, три роли. Всеки има свои файлове, за да не си пречите.**

<div class="slide-roles" markdown>
<div class="slide-role" markdown>
### Product owner

идеята, обхвата и плана

`PROJECT.md`
</div>

<div class="slide-role" markdown>
### Designer / frontend

визия, анимации, JavaScript

`DESIGN.md` `static/` `templates/`
</div>

<div class="slide-role" markdown>
### Backend developer

данни, логика, тестове

`controllers/` `models/` `schema.sql` `tests/`
</div>
</div>

**Цел:** говорете си: комуникацията в отбора е най-важна за успеха.

> **Бележки:** Нека отборите изберат роли сега. Ролите са фокус, не ключалка: всеки може да пипне всичко,
> но е добре да каже на съотборника, за да не се застъпват. Във втората част Claude ще пита за ролята при всеки старт.

---

## D9. Ролите в отбора
`track: node`

**Трима в отбора, три роли. Всеки има свои файлове, за да не си пречите.**

<div class="slide-roles" markdown>
<div class="slide-role" markdown>
### Product owner

идеята, обхвата и плана

`PROJECT.md`
</div>

<div class="slide-role" markdown>
### Designer / frontend

визия, анимации, JavaScript

`DESIGN.md` `src/public/` `src/views/`
</div>

<div class="slide-role" markdown>
### Backend developer

данни, логика, тестове

`src/controllers/` `src/models/` `prisma/schema.prisma` `tests/`
</div>
</div>

**Цел:** говорете си: комуникацията в отбора е най-важна за успеха.

> **Бележки:** Нека отборите изберат роли сега. Ролите са фокус, не ключалка: всеки може да пипне всичко,
> но е добре да каже на съотборника, за да не се застъпват. Във втората част Claude ще пита за ролята при всеки старт.

---

## D10. Когато нещо не работи
`track: python`

**Грешката е информация, не провал. Намери какво виждаш и опитай това под него.**

<div class="slide-fixes" markdown>
- **`command not found` / „не е разпозната“** нов терминал, после целия VS Code
- **Windows: командата не тръгва** редът започва ли с `PS`?
- **`gh`: not logged in** `gh auth login`
- **`no such table`** базата липсва: `uv run flask --app flask_template init-db`
- **браузърът: can't connect** терминалът показва ли `Running on http://127.0.0.1:8000`?
- **`Address already in use`** сайтът вече върви в друг терминал: `Ctrl + C` там
- **Нищо от горното?** копирай **целия** текст на грешката и питай ментора
</div>

> **Бележки:** Грешката е информация, не провал. Научи ги да копират целия текст, а не да го преразказват.
> Пълната таблица е в README на проекта, раздел "Something went wrong?".

---

## D10. Когато нещо не работи
`track: node`

**Грешката е информация, не провал. Намери какво виждаш и опитай това под него.**

<div class="slide-fixes" markdown>
- **`command not found` / „не е разпозната“** нов терминал, после целия VS Code
- **`npm.ps1 cannot be loaded`** `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` → `Y`
- **`gh`: not logged in** `gh auth login`
- **`Cannot find module`** `npm install` отново
- **`The table ... does not exist`** `npm run db:init` (и `npm run db:seed`)
- **браузърът: can't connect** терминалът показва ли `Running on http://localhost:8000`?
- **Нищо от горното?** копирай **целия** текст на грешката и питай ментора
</div>

> **Бележки:** Грешката е информация, не провал. Научи ги да копират целия текст, а не да го преразказват.
> Пълната таблица е в README на проекта, раздел "Something went wrong?".

---

## D11. Чеклист ✓
`track: python`

**Отвори този слайд на своя компютър и отметни всеки ред, който работи при теб. Сайтът помни отметките.**

<div class="slide-checklist" markdown>
- [ ] `code --version` (или VS Code се отваря)
- [ ] `git --version`
- [ ] `gh auth status` → *Logged in*
- [ ] `uv --version`
- [ ] Проектът е clone-нат и отворен във VS Code
- [ ] (собственик на fork-а) в **Actions** се вижда **tests**
- [ ] (собственик на fork-а) `main` е защитен
- [ ] http://localhost:8000 показва сайта
- [ ] Отборът е избрал роли
</div>

**Цел:** всичко е отметнато. Следва част 2: AI помощникът Claude Code и работа в отбор.

> **Бележки:** Обясни как се ползва листът (отвори сайта, стигни до този слайд, натискай квадратчетата) и
> дай време всеки да го мине сам. На които нещо не работи: остават 10 минути или пишат в
> чата на курса със снимка на грешката. Напомни: този сайт в режим "четене" е тяхното ръководство вкъщи.
> Втората част започва оттук: без работещ проект Claude няма с какво да работи.

---

## D11. Чеклист ✓
`track: node`

**Отвори този слайд на своя компютър и отметни всеки ред, който работи при теб. Сайтът помни отметките.**

<div class="slide-checklist" markdown>
- [ ] `code --version` (или VS Code се отваря)
- [ ] `git --version`
- [ ] `gh auth status` → *Logged in*
- [ ] `node --version` → 22.13+ и `npm --version`
- [ ] Проектът е clone-нат и отворен във VS Code
- [ ] (собственик на fork-а) в **Actions** се вижда **tests**
- [ ] (собственик на fork-а) `main` е защитен
- [ ] http://localhost:8000 показва сайта
- [ ] Отборът е избрал роли
</div>

**Цел:** всичко е отметнато. Следва част 2: AI помощникът Claude Code и работа в отбор.

> **Бележки:** Обясни как се ползва листът (отвори сайта, стигни до този слайд, натискай квадратчетата) и
> дай време всеки да го мине сам. На които нещо не работи: остават 10 минути или пишат в
> чата на курса със снимка на грешката. Напомни: този сайт в режим "четене" е тяхното ръководство вкъщи.
> Втората част започва оттук: без работещ проект Claude няма с какво да работи.
