import os
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME'))
 for width in [360,1366]:
  page=b.new_page(viewport=dict(width=width,height=900))
  errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.route('**/*', lambda r: r.fulfill(body=Path('src/MiRouter.asp').read_text(),content_type='text/html') if r.request.url.endswith('/MiRouter.asp') else r.fulfill(body=Path('src/theme.js').read_text(),content_type='text/javascript') if r.request.url.endswith('/mr-theme.js') else r.fulfill(json=dict(ram=dict(free=98304),cpu=dict(total=100,busy=11),uptime=dict(days=1,hours=2,minutes=3),wifi2=dict(state=1),wifi5=dict(state=0))))
  page.goto('http://mock/MiRouter.asp')
  page.wait_for_selector('text=96.0 MiB',timeout=3000)
  page.evaluate('update({ram:{free:1024},cpu:{busy:31,total:200},uptime:{days:1,hours:3,minutes:7},wifi2:{state:1},wifi5:{state:1}})')
  assert page.inner_text('#cpu')=='20%'
  page.click('#theme')
  for item in page.locator('summary').all(): item.click()
  page.click('[data-tone="#8b5cf6"]')
  assert page.input_value('#mrColor')=='#8b5cf6'
  page.fill('#mrCode','#123456')
  page.press('#mrCode','Tab')
  page.reload()
  assert page.input_value('#mrColor')=='#123456'
  assert page.locator('body').get_attribute('class')!='dark'
  assert 'Design by Trường' in page.inner_text('header')
  for item in page.locator('summary').all(): item.click()
  page.click('#mrReset')
  assert page.input_value('#mrColor')=='#14b896'
  page.fill('#rules','192.168.2.5,6000,900')
  page.click('#make')
  assert 'mrqos' in page.input_value('#cmd')
  page.fill('#rules','192.168.2.5,6000,900;echo')
  page.click('#make')
  assert 'mrqos' not in page.input_value('#cmd')
  page.select_option('#dns',index=1)
  assert '1.1.1.1' in page.input_value('#conf')
  assert page.input_value('#cron')=='0 4 * * * /sbin/reboot'
  assert page.evaluate('document.documentElement.scrollWidth')==width
  print(width,errors)
  assert not errors
  page.close()
 b.close()
