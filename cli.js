#!/usr/bin/env node

/**
 * =====================================================================
 * 🍎 Portfolio Meta CLI — 一鍵開箱主控台
 * =====================================================================
 * [技術] 這是一個零依賴、純內建模組的互動式 TUI。
 *        1. 自動解析 repos.yaml，免去 js-yaml 第三方包依賴。
 *        2. 偵測並自動 Git Clone 缺失的 Flagships 倉庫。
 *        3. 鍵盤監聽與 ANSI 渲染，提供 iOS 控制中心般的極簡質感。
 *        4. 整合測試與 PM2 監管一鍵啟動。
 * =====================================================================
 */

import fs from 'fs';
import path from 'path';
import { spawn, execSync } from 'child_process';
import readline from 'readline';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// ANSI 顏色定義，用以實現極致的視覺對比與微調
const colors = {
  reset: '\x1b[0m',
  bold: '\x1b[1m',
  dim: '\x1b[2m',
  green: '\x1b[32m',
  blue: '\x1b[34m',
  cyan: '\x1b[36m',
  yellow: '\x1b[33m',
  red: '\x1b[31m',
  magenta: '\x1b[35m',
  bgGreen: '\x1b[42m',
  bgRed: '\x1b[41m',
  black: '\x1b[30m'
};

// 確保在非 TTY 環境下不會因為 setRawMode 報錯
function setRawModeSafe(val) {
  if (process.stdin.isTTY) {
    process.stdin.setRawMode(val);
  }
}

// 讀取並手動解析 repos.yaml 以保持零依賴
function loadRepos() {
  const yamlPath = path.resolve(__dirname, 'repos.yaml');
  if (!fs.existsSync(yamlPath)) {
    console.error(`${colors.red}❌ 找不到 repos.yaml${colors.reset}`);
    process.exit(1);
  }
  const content = fs.readFileSync(yamlPath, 'utf8');
  const repos = [];
  const blocks = content.split('\n\n');

  for (const block of blocks) {
    const idMatch = block.match(/id:\s*([^\n]+)/);
    const nameMatch = block.match(/display_name:\s*([^\n]+)/);
    const pathMatch = block.match(/path:\s*([^\n]+)/);
    const remoteMatch = block.match(/remote:\s*([^\n]+)/);
    const branchMatch = block.match(/branch:\s*([^\n]+)/);

    if (idMatch && pathMatch) {
      repos.push({
        id: idMatch[1].trim(),
        display_name: nameMatch ? nameMatch[1].trim() : idMatch[1].trim(),
        path: pathMatch[1].trim(),
        remote: remoteMatch && remoteMatch[1].trim() !== 'null' ? remoteMatch[1].trim() : null,
        branch: branchMatch ? branchMatch[1].trim() : 'main'
      });
    }
  }
  return repos;
}

const repos = loadRepos();
let selectedIndex = 0;

// 選項定義
const menuOptions = [
  {
    label: '🧠 啟動 AI 記憶系統 (nanoclaw-markdown-agent)',
    action: () => launchService('nanoclaw-markdown-agent')
  },
  {
    label: '🎵 啟動音樂發行管線 (music-release-agent & lyrics-vault-service)',
    action: () => launchService('music-release-agent')
  },
  {
    label: '🎙️ 啟動 YouTube Podcast 翻譯器 (youtube-podcast-translator)',
    action: () => launchService('youtube-podcast-translator')
  },
  {
    label: '🧪 運行全系統整合測試套件 (並行檢驗所有 Flagships)',
    action: runAllTests
  },
  {
    label: '🧹 關閉所有 PM2 服務 (npx pm2 kill)',
    action: killAllPm2
  },
  {
    label: '🚪 離開',
    action: () => {
      console.clear();
      process.exit(0);
    }
  }
];

// 檢查並引導 Git Clone 缺失的目錄
function bootstrapRepos() {
  console.clear();
  console.log(`${colors.bold}${colors.cyan}🍎 Sunpochin's Portfolio Console — 自我引導協議${colors.reset}`);
  console.log(`${colors.dim}-------------------------------------------------------${colors.reset}\n`);

  let missingCount = 0;
  for (const repo of repos) {
    const repoAbsPath = path.resolve(__dirname, repo.path);
    if (!fs.existsSync(repoAbsPath)) {
      missingCount++;
      console.log(`${colors.yellow}⚠️ 偵測到缺失專案：${repo.display_name}${colors.reset}`);
      console.log(`   預期路徑：${colors.dim}${repoAbsPath}${colors.reset}`);
      if (!repo.remote) {
        console.log(`   ${colors.red}❌ 無法自動下載：此專案未配置 Remote URL。${colors.reset}\n`);
        continue;
      }
      
      const parentDir = path.dirname(repoAbsPath);
      if (!fs.existsSync(parentDir)) {
        fs.mkdirSync(parentDir, { recursive: true });
      }

      console.log(`   ${colors.green}➡️ 正在拉取：git clone -b ${repo.branch} ${repo.remote}${colors.reset}`);
      try {
        execSync(`git clone -b ${repo.branch} ${repo.remote} "${path.basename(repoAbsPath)}"`, {
          cwd: parentDir,
          stdio: 'inherit'
        });
        console.log(`${colors.green}   ✅ 成功拉取 ${repo.display_name}！${colors.reset}\n`);
      } catch (err) {
        console.error(`${colors.red}   ❌ 拉取失敗：${err.message}${colors.reset}\n`);
      }
    }
  }

  if (missingCount > 0) {
    console.log(`${colors.bold}${colors.green}引導程序完成，請按任意鍵進入控制台...${colors.reset}`);
    setRawModeSafe(true);
    process.stdin.resume();
    return new Promise((resolve) => {
      process.stdin.once('data', () => {
        resolve();
      });
    });
  }
  return Promise.resolve();
}

// 確保 .env 存在，如果不存在則從 .env.example 複製一份
function ensureEnvFile(dirPath) {
  const envPath = path.join(dirPath, '.env');
  const envExamplePath = path.join(dirPath, '.env.example');
  if (!fs.existsSync(envPath) && fs.existsSync(envExamplePath)) {
    console.log(`${colors.cyan}📝 未偵測到 .env，已自動從 .env.example 建立模擬設定...${colors.reset}`);
    try {
      fs.copyFileSync(envExamplePath, envPath);
      console.log(`${colors.green}   ✅ .env 備置完成！${colors.reset}`);
    } catch (err) {
      console.error(`${colors.red}   ❌ 複製 .env 失敗：${err.message}${colors.reset}`);
    }
  }
}

// 執行 npm install（若無 node_modules）
function ensureDependencies(dirPath) {
  const nodeModulesPath = path.join(dirPath, 'node_modules');
  if (!fs.existsSync(nodeModulesPath)) {
    console.log(`${colors.cyan}📦 偵測到缺少 node_modules，正在執行 npm install...${colors.reset}`);
    try {
      execSync('npm install', { cwd: dirPath, stdio: 'inherit' });
      console.log(`${colors.green}✅ 依賴安裝完成！${colors.reset}`);
    } catch (err) {
      console.error(`${colors.red}❌ 安裝失敗：${err.message}${colors.reset}`);
    }
  }
}

// 啟動指定服務
function launchService(repoId) {
  const repo = repos.find((r) => r.id === repoId);
  if (!repo) return;
  const repoAbsPath = path.resolve(__dirname, repo.path);

  console.clear();
  console.log(`${colors.bold}${colors.green}🚀 正在啟動：${repo.display_name}...${colors.reset}`);
  
  // 備置主專案的 .env
  ensureEnvFile(repoAbsPath);
  
  // 如果是 music-release-agent，也一併備置 companion services 的 .env
  if (repoId === 'music-release-agent') {
    const lyricsPath = path.resolve(repoAbsPath, '../lyrics-vault-service');
    const socialPath = path.resolve(repoAbsPath, '../social-post-service');
    if (fs.existsSync(lyricsPath)) ensureEnvFile(lyricsPath);
    if (fs.existsSync(socialPath)) ensureEnvFile(socialPath);
  }

  ensureDependencies(repoAbsPath);

  // 1. 若該專案具備 ecosystem.config.cjs，則使用 PM2 啟動
  const pm2Config = path.join(repoAbsPath, 'ecosystem.config.cjs');
  if (fs.existsSync(pm2Config)) {
    console.log(`${colors.dim}使用 PM2 啟動集線配置...${colors.reset}`);
    try {
      execSync('npx pm2 start ecosystem.config.cjs', { cwd: repoAbsPath, stdio: 'inherit' });
      console.log(`\n${colors.bold}${colors.green}🎉 服務已於背景啟動！${colors.reset}`);
      console.log(`   您可以輸入 ${colors.cyan}npx pm2 list${colors.reset} 來監管執行期產物。`);
      if (repoId === 'music-release-agent') {
        console.log(`   Dashboard 網址：${colors.blue}http://localhost:5173${colors.reset}`);
        execSync('open http://localhost:5173 || true');
      } else if (repoId === 'nanoclaw-markdown-agent') {
        console.log(`   Observability 網址：${colors.blue}http://localhost:3001/dashboard${colors.reset}`);
        execSync('open http://localhost:3001/dashboard || true');
      }
    } catch (err) {
      console.error(`${colors.red}❌ PM2 啟動失敗：${err.message}${colors.reset}`);
    }
  } else {
    // 2. 針對沒有 PM2 配置的專案，使用 pm2 直接拉起 server.js 以防 node 懸空
    console.log(`${colors.dim}使用 PM2 直接掛載 server.js...${colors.reset}`);
    try {
      execSync(`npx pm2 start server.js --name "${repo.id}"`, { cwd: repoAbsPath, stdio: 'inherit' });
      console.log(`\n${colors.bold}${colors.green}🎉 服務已於背景啟動！${colors.reset}`);
      if (repoId === 'youtube-podcast-translator') {
        console.log(`   Dashboard 網址：${colors.blue}http://localhost:5174${colors.reset}`);
        // 嘗試啟動前端 Vite dashboard
        const dashboardDir = path.join(repoAbsPath, 'dashboard');
        if (fs.existsSync(dashboardDir)) {
          console.log(`${colors.dim}同步啟動前端 UI 控制台...${colors.reset}`);
          ensureDependencies(dashboardDir);
          execSync(`npx pm2 start npm --name "${repo.id}-dashboard" -- run dev --cwd "${dashboardDir}"`, {
            cwd: repoAbsPath,
            stdio: 'inherit'
          });
        }
        execSync('open http://localhost:5174 || true');
      }
    } catch (err) {
      console.error(`${colors.red}❌ 啟動失敗：${err.message}${colors.reset}`);
    }
  }

  pressAnyKeyToReturn();
}

// 關閉 PM2 服務
function killAllPm2() {
  console.clear();
  console.log(`${colors.bold}${colors.red}🧹 正在關閉所有背景 PM2 服務...${colors.reset}`);
  try {
    execSync('npx pm2 kill', { stdio: 'inherit' });
    console.log(`\n${colors.green}✅ 所有背景服務已被強制清除。${colors.reset}`);
  } catch (err) {
    console.error(`${colors.red}❌ 執行失敗：${err.message}${colors.reset}`);
  }
  pressAnyKeyToReturn();
}

// 運行整合測試
async function runAllTests() {
  console.clear();
  console.log(`${colors.bold}${colors.cyan}🧪 正在運行全系統整合測試套件...${colors.reset}`);
  console.log(`${colors.dim}-------------------------------------------------------${colors.reset}\n`);

  const results = [];
  for (const repo of repos) {
    const repoAbsPath = path.resolve(__dirname, repo.path);
    if (!fs.existsSync(repoAbsPath)) {
      results.push({ name: repo.display_name, status: 'SKIPPED (未下載)' });
      continue;
    }
    console.log(`➡️ 正在測試：${colors.bold}${repo.display_name}${colors.reset}...`);
    ensureDependencies(repoAbsPath);

    try {
      execSync('npm test', { cwd: repoAbsPath, stdio: 'inherit' });
      results.push({ name: repo.display_name, status: 'PASS', ok: true });
    } catch {
      results.push({ name: repo.display_name, status: 'FAIL', ok: false });
    }
    console.log('\n');
  }

  // 繪製結果摘要面板
  console.log(`${colors.bold}================ 測試檢驗總報告 ================${colors.reset}`);
  for (const res of results) {
    const statusColor = res.ok ? colors.green : (res.status.startsWith('SKIP') ? colors.yellow : colors.red);
    const badge = res.ok 
      ? `${colors.bgGreen}${colors.black} PASS ${colors.reset}` 
      : `${colors.bgRed}${colors.black} ${res.status} ${colors.reset}`;

    console.log(`* ${res.name.padEnd(35)} -> [${statusColor}${res.status}${colors.reset}] ${badge}`);
  }
  console.log(`${colors.bold}================================================${colors.reset}`);

  pressAnyKeyToReturn();
}

function pressAnyKeyToReturn() {
  console.log(`\n${colors.dim}請按任意鍵返回主選單...${colors.reset}`);
  setRawModeSafe(true);
  process.stdin.resume();
  process.stdin.once('data', () => {
    showMenu();
  });
}

// 繪製選單
function renderMenu() {
  console.clear();
  console.log(`${colors.bold}${colors.green}🍏 Sunpochin's Portfolio Console${colors.reset}`);
  console.log(`${colors.dim}請使用 [↑/↓] 鍵選擇，[Enter] 確認動作${colors.reset}`);
  console.log(`${colors.cyan}💡 提示：本主控台配置了「零憑證模擬降級」，無 API 密鑰時會自動啟用離線展示模式。${colors.reset}`);
  console.log(`${colors.dim}----------------------------------------------${colors.reset}`);

  for (let i = 0; i < menuOptions.length; i++) {
    const option = menuOptions[i];
    if (i === selectedIndex) {
      console.log(`${colors.green} 👉 ${colors.bold}${option.label}${colors.reset}`);
    } else {
      console.log(`    ${colors.dim}${option.label}${colors.reset}`);
    }
  }
  console.log(`${colors.dim}----------------------------------------------${colors.reset}`);
}

// 設定鍵盤監聽並啟動選單
function showMenu() {
  renderMenu();

  setRawModeSafe(true);
  process.stdin.resume();
  process.stdin.setEncoding('utf8');

  // 清除舊的監聽以防重複觸發
  process.stdin.removeAllListeners('data');
  process.stdin.on('data', handleMenuInput);
}

function handleMenuInput(key) {
  // Ctrl+C 退出
  if (key === '\u0003') {
    console.clear();
    process.exit(0);
  }

  // 監聽上下方向鍵 (ANSI sequence)
  if (key === '\u001b[A') { // Up
    selectedIndex = (selectedIndex - 1 + menuOptions.length) % menuOptions.length;
    renderMenu();
  } else if (key === '\u001b[B') { // Down
    selectedIndex = (selectedIndex + 1) % menuOptions.length;
    renderMenu();
  } else if (key === '\r' || key === '\n') { // Enter
    setRawModeSafe(false);
    process.stdin.pause();
    menuOptions[selectedIndex].action();
  }
}

// 啟動入口
async function main() {
  await bootstrapRepos();
  showMenu();
}

main();
