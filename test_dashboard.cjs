const fs=require('node:fs'),assert=require('node:assert/strict')
const source=fs.readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0]
new Function(source)
const parse=new Function(source.split('let data,report')[0]+';return parse')()
assert.deepEqual(parse(fs.readFileSync('sample_ssh.log.txt','utf8')).entries,[['192.0.2.8',3]])
assert.equal(parse(fs.readFileSync('sample_logs.txt','utf8')).total,5)
assert.equal(parse('[FAILED LOGIN] ip=999.0.0.1').skipped,1)
