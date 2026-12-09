import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const windows = process.platform === 'win32';
const command = windows ? 'py' : 'python3';
const flags = windows ? ['-3'] : [];
const entry = fileURLToPath(new URL('server.py', import.meta.url));
const server = spawn(command, [...flags, '-B', '-X', 'utf8', entry], { stdio: 'inherit', windowsHide: true });

server.on('error', error => {
  console.error(`huangdou-meme requires Python 3 (${command}): ${error.message}`);
  process.exitCode = 1;
});
server.on('exit', (status) => { process.exitCode = status ?? 1; });
process.on('SIGTERM', () => server.kill());
