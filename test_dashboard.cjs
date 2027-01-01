const fs=require('node:fs'),assert=require('node:assert/strict')
const source=fs.readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0]
new Function(source)
const parse=new Function(source.split('let data,report')[0]+';return parse')()
assert.deepEqual(parse(fs.readFileSync('sample_ssh.log.txt','utf8')).entries,[['192.0.2.8',3]])
assert.equal(parse(fs.readFileSync('sample_logs.txt','utf8')).total,5)
assert.equal(parse('[FAILED LOGIN] ip=999.0.0.1').skipped,1)
const mixed=[
  'Jan  1 10:02:00 lab sshd[100]: Failed password for invalid user demo from 192.0.2.8 port 51000 ssh2',
  '2026-10-11 09:01:10 [FAILED LOGIN] user=admin ip=192.0.2.8',
  'Jan  1 10:04:00 lab sshd[102]: Accepted password for demo from 198.51.100.6 port 51002 ssh2',
  '',
  '2026-10-11 09:01:15 [FAILED LOGIN] user=admin ip=999.0.0.1',
].join('\n')
const mixedResult=parse(mixed)
assert.equal(mixedResult.events,4)
assert.equal(mixedResult.total,2)
assert.deepEqual(mixedResult.entries,[['192.0.2.8',2]])
assert.equal(mixedResult.skipped,1)
