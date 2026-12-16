import { readFileSync } from 'node:fs'

try {
  const report = JSON.parse(readFileSync(process.argv[2], 'utf8'))
  const critical = report.metadata?.vulnerabilities?.critical
  if (report.error || !Number.isInteger(critical) || critical < 0) {
    throw new Error('npm audit did not return valid severity counts')
  }
  console.log(`npm audit: ${critical} critical finding(s)`)
  if (critical > 0) process.exitCode = 1
} catch (error) {
  console.error(`Security gate: ${error.message}`)
  process.exitCode = 1
}
