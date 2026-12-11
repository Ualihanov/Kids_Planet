(async function(){
const {chromium}=require(process.env.KIDS_PLAYWRIGHT);
const fs=require("node:fs");
const assert=require("node:assert/strict");
const base=process.env.KIDS_TEST_URL||"http://127.0.0.1:8765";
const runId=Date.now();
const out="docs/screenshots";
fs.mkdirSync(out,{recursive:true});
const browser=await chromium.launch({channel:"msedge",headless:true});
try{
const page=await browser.newPage({viewport:{width:1440,height:1000},baseURL:base});
const errors=[];
page.on("pageerror",error=>errors.push(error.message));
const heading=async name=>page.getByRole("heading",{name,exact:true}).first().waitFor();
const shot=async name=>page.screenshot({path:`${out}/${name}.png`,animations:"disabled"});
const fill=async values=>{
for(const [name,value] of Object.entries(values)) await page.locator(`main [name="${name}"]`).fill(value);
};
const button=async name=>page.locator("main").getByRole("button",{name,exact:true}).first().click();
await page.goto("/");
await heading("Ойыншықтар әлемі");
await shot("01-home");
await page.getByRole("button",{name:"РУС"}).click();
await heading("Мир любимых игрушек");
await page.getByRole("button",{name:"ҚАЗ"}).click();
await heading("Ойыншықтар әлемі");
console.log("Desktop storefront and Kazakh/Russian switch: passed");
const mobile=await browser.newPage({viewport:{width:390,height:844},isMobile:true,deviceScaleFactor:1,baseURL:base});
await mobile.goto("/");
await mobile.getByRole("heading",{name:"Ойыншықтар әлемі"}).waitFor();
assert.equal(await mobile.evaluate(()=>document.documentElement.scrollWidth),390);
await mobile.screenshot({path:`${out}/02-mobile.png`,fullPage:false});
await mobile.close();
console.log("Mobile storefront at 390px without page overflow: passed");

const email=`buyer-${runId}@example.com`;
const password="Browser-Test-2026";
await page.goto("/register");
await heading("Тіркелу");
await fill({name:"Сынақ сатып алушы",email,password});
await button("Тіркелу");
await heading("Жеке кабинет");
await page.goto("/catalog");
await heading("Каталог");
await fill({q:"КЕМПІР",min_price:"5000",max_price:"5500",age:"2"});
await page.locator("main [name=category]").selectOption("1");
await button("Сүзгілеу");
await heading("Кемпірқосақ пирамидасы");
assert.equal(await page.locator(".card").count(),1);
await shot("03-filter");
await page.locator(".card h3 a").click();
await heading("Кемпірқосақ пирамидасы");
await button("Таңдаулыға қосу");
await page.getByRole("button",{name:"Таңдаулыдан өшіру",exact:true}).waitFor();
await fill({comment:"Браузердегі сынақ пікірі"});
await button("Сақтау");
await page.getByText("Браузердегі сынақ пікірі",{exact:true}).waitFor();
await shot("04-product");
await button("Себетке қосу");
await page.getByText("Тауар себетке қосылды",{exact:true}).waitFor();
await page.locator(".cart-link").click();
await heading("Себет");
await fill({quantity:"2"});
await button("Сақтау");
await page.getByText(/10.980 ₸/).first().waitFor();
await shot("05-cart");
await page.getByRole("link",{name:"Тапсырыс рәсімдеу",exact:true}).click();
await heading("Тапсырыс рәсімдеу");
await fill({phone:"+7 700 123 4567",city:"Қызылорда",address:"Сынақ көшесі 1",promo_code:"PLANET10"});
await shot("06-checkout");
await button("Тапсырысты жіберу");
await heading("Жеке кабинет");
await page.locator("details[open] summary").filter({hasText:/KP-\d+/}).waitFor();
await shot("07-history");
console.log("Registration, catalog filters, product review, favorite, cart and checkout in UI: passed");
await button("Шығу");
await heading("Ойыншықтар әлемі");

await page.goto("/login");
await fill({email:"browser-admin@example.com",password:process.env.KIDS_BROWSER_ADMIN});
await button("Кіру");
await heading("Жеке кабинет");
await page.getByRole("link",{name:"Әкімші панелі"}).click();
await heading("Әкімші панелі");
await button("Қосу · Тауарлар");
await heading("Қосу · Тауарлар");
const productName=`Браузер сынағы ${runId}`;
await fill({name:productName,name_ru:"Тест браузера",description:"Уақытша тест тауары",
  description_ru:"Временный товар",price:"1000",stock:"3",min_age:"3"});
await page.locator("main [name=file]").setInputFiles("app/static/images/bear.webp");
await button("Сақтау");
const adminProduct=page.locator(".admin-list > .row").filter({hasText:productName});
await adminProduct.waitFor();
await adminProduct.getByRole("button",{name:"Өзгерту"}).click();
await fill({stock:"7"});
await button("Сақтау");
await adminProduct.getByText(/Қоймадағы саны 7/).waitFor();
await shot("08-admin");
page.once("dialog",dialog=>dialog.accept());
await adminProduct.getByRole("button",{name:"Жою"}).click();
await adminProduct.waitFor({state:"detached"});
console.log("Admin login and product upload, create, edit, delete in UI: passed");

await page.goto("/docs");
const endpoint=page.locator(".opblock").filter({has:page.locator(".opblock-summary-path").getByText("/api/products",{exact:true})}).filter({has:page.getByText("GET",{exact:true})}).first();
await endpoint.locator(".opblock-summary").click({timeout:12000});
await endpoint.getByRole("button",{name:"Try it out"}).click();
const [response]=await Promise.all([
  page.waitForResponse(r=>new URL(r.url()).pathname==="/api/products"&&r.request().method()==="GET"),
  endpoint.getByRole("button",{name:"Execute"}).click()
]);
assert.equal(response.status(),200);
await endpoint.locator(".live-responses-table").getByText("200",{exact:true}).waitFor();
await shot("09-swagger");
const invalid=await page.request.get(`${base}/api/products?limit=0`);
assert.equal(invalid.status(),422);
fs.writeFileSync("docs/api-examples.json",JSON.stringify({
  catalog:{status:response.status(),body:await response.json()},
  invalidLimit:{status:invalid.status(),body:await invalid.json()},
},null,2));
console.log("Swagger UI Try it out / Execute and captured 422 response: passed");
assert.deepEqual(errors,[]);
}finally{await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});