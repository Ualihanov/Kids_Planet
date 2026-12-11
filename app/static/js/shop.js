await (async function(){
const words={
skip:["Негізгі мазмұн","Основное содержание"],ribbon:["✦   Кішкентайларға үлкен қуаныш","✦   Большая радость для малышей"],brand:["ОЙЫНШЫҚТАР ДҮКЕНІ","МАГАЗИН ИГРУШЕК"],search:["Ойыншық іздеу","Поиск игрушек"],find:["Іздеу","Поиск"],login:["Кіру","Войти"],register:["Тіркелу","Регистрация"],cart:["Себет","Корзина"],catalog:["Каталог","Каталог"],home:["Басты бет","Главная"],popular:["Танымал","Популярное"],new:["Жаңа тауарлар","Новинки"],sale:["Жеңілдіктер","Скидки"],loading:["Жүктелуде…","Загрузка…"],footer:["Ойыншықтардың оқу интернет-дүкені","Учебный интернет-магазин игрушек"],hero:["Ойыншықтар әлемі","Мир любимых игрушек"],heroText:["Балаңыздың жасына, қызығушылығына және бюджетіңізге сай ойыншық табыңыз.","Найдите игрушку по возрасту, интересам ребёнка и вашему бюджету."],browse:["Каталогты ашу","Открыть каталог"],categories:["Ойыншық санаттары","Категории игрушек"],all:["Барлығын көру","Смотреть всё"],add:["Себетке қосу","В корзину"],added:["Тауар себетке қосылды","Товар добавлен в корзину"],sold:["Қоймада жоқ","Нет в наличии"],years:["жастан бастап","лет и старше"],stock:["Қоймадағы саны","В наличии"],category:["Санат","Категория"],any:["Барлығы","Все"],min:["Ең төмен баға","Цена от"],max:["Ең жоғары баға","Цена до"],age:["Баланың жасы","Возраст ребёнка"],sort:["Сұрыптау","Сортировка"],asc:["Алдымен арзаны","Сначала дешевле"],desc:["Алдымен қымбаты","Сначала дороже"],apply:["Сүзгілеу","Применить"],clear:["Тазарту","Сбросить"],none:["Тауар табылмады","Товары не найдены"],prev:["Алдыңғы","Назад"],next:["Келесі","Далее"],reviews:["Пікірлер","Отзывы"],noReviews:["Әзірге пікір жоқ","Отзывов пока нет"],rating:["Баға","Оценка"],comment:["Пікір","Комментарий"],save:["Сақтау","Сохранить"],saved:["Өзгерістер сақталды","Изменения сохранены"],favorite:["Таңдаулыға қосу","В избранное"],unfavorite:["Таңдаулыдан өшіру","Убрать из избранного"],favorites:["Таңдаулы тауарлар","Избранное"],name:["Аты-жөні","Имя и фамилия"],email:["Электрондық пошта","Электронная почта"],password:["Құпиясөз","Пароль"],profile:["Жеке кабинет","Личный кабинет"],logout:["Шығу","Выйти"],emptyCart:["Себет бос","Корзина пуста"],quantity:["Саны","Количество"],remove:["Жою","Удалить"],total:["Жалпы құны","Итого"],checkout:["Тапсырыс рәсімдеу","Оформить заказ"],phone:["Телефон","Телефон"],city:["Қала","Город"],address:["Жеткізу мекенжайы","Адрес доставки"],promo:["Промокод","Промокод"],payment:["Демонстрациялық тапсырыс. Ақша алынбайды.","Демонстрационный заказ. Деньги не списываются."],place:["Тапсырысты жіберу","Отправить заказ"],placed:["Тапсырыс қабылданды","Заказ принят"],history:["Тапсырыстар тарихы","История заказов"],noOrders:["Тапсырыс әлі жоқ","Заказов пока нет"],pending:["Қабылданды","Принят"],confirmed:["Расталды","Подтверждён"],shipped:["Жолда","В пути"],delivered:["Жеткізілді","Доставлен"],discount:["Жеңілдік","Скидка"],admin:["Әкімші панелі","Панель администратора"],products:["Тауарлар","Товары"],orders:["Тапсырыстар","Заказы"],create:["Қосу","Добавить"],edit:["Өзгерту","Редактировать"],cancel:["Бас тарту","Отмена"],name_kk:["Қазақша атауы","Название на казахском"],name_ru:["Орысша атауы","Название на русском"],description_kk:["Қазақша сипаттамасы","Описание на казахском"],description_ru:["Орысша сипаттамасы","Описание на русском"],price:["Бағасы","Цена"],old_price:["Бастапқы бағасы","Старая цена"],image:["Сурет","Изображение"],image_path:["Бар суреттің жолы","Путь текущего изображения"],image_help:["5 МБ-қа дейін: PNG, JPEG, WebP","До 5 МБ: PNG, JPEG, WebP"],confirmRemove:["Осы жазбаны жою керек пе?","Удалить эту запись?"],loginFirst:["Жалғастыру үшін кіріңіз.","Войдите, чтобы продолжить."],error:["Сұраныс орындалмады. Қайталап көріңіз.","Не удалось выполнить запрос. Попробуйте снова."],invalid:["Енгізілген өрістерді тексеріңіз.","Проверьте введённые поля."],email_exists:["Бұл email тіркелген.","Этот email уже зарегистрирован."],bad_credentials:["Email немесе құпиясөз дұрыс емес.","Неверный email или пароль."],invalid_token:["Сессия аяқталды. Қайта кіріңіз.","Сессия завершилась. Войдите снова."],stock_conflict:["Қоймадағы саны жеткіліксіз немесе тауар қолжетімсіз.","Товара недостаточно или он недоступен."],admin_required:["Бұл бөлім әкімшіге ғана қолжетімді.","Раздел доступен только администратору."],category_conflict:["Санат қайталанады немесе онда тауарлар бар.","Категория уже существует или содержит товары."],product_missing:["Тауар табылмады.","Товар не найден."],invalid_promo:["Промокод табылмады.","Промокод не найден."],invalid_image:["Сурет пішімін тексеріңіз.","Проверьте формат изображения."],image_size:["Сурет өлшемі тым үлкен.","Изображение слишком большое."],image_missing:["Суретті таңдаңыз.","Выберите изображение."],price_range:["Ең төмен баға ең жоғары бағадан аспауы керек.","Минимальная цена должна быть не выше максимальной."],category_missing:["Санат табылмады.","Категория не найдена."],empty_cart:["Себет бос.","Корзина пуста."],unavailable:["Тауар қолжетімсіз","Товар недоступен"]
};
const lang=localStorage.getItem("kids-lang")==="ru"?"ru":"kk";
const ru=lang==="ru";
const t=k=>words[k]?.[ru?1:0]??k;
const e=value=>String(value??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const local=(p,k="name")=>e(p[ru?`${k}_ru`:k]);
const money=value=>`${new Intl.NumberFormat(lang==="kk"?"kk-KZ":"ru-RU").format(value)} ₸`;
const params=new URLSearchParams(location.search);
const path=location.pathname;
const main=document.querySelector("main");
const tokenKey="kids-token";
let user=null, timer;
const token=()=>sessionStorage.getItem(tokenKey);
document.documentElement.lang=lang;
document.title=`Kids Planet — ${t("brand").toLowerCase()}`;
document.querySelectorAll("[data-i]").forEach(el=>el.textContent=t(el.dataset.i));
document.querySelectorAll("[data-placeholder]").forEach(el=>el.placeholder=t(el.dataset.placeholder));
document.querySelectorAll("[data-lang]").forEach(el=>{
  el.setAttribute("aria-pressed",String(el.dataset.lang===lang));
  el.onclick=()=>{localStorage.setItem("kids-lang",el.dataset.lang);location.reload();};
});
document.querySelector(".search input").value=params.get("q")||"";

function notify(message){
  const toast=document.querySelector("#toast");
  toast.textContent=message;
  toast.classList.add("show");
  clearTimeout(timer);
  timer=setTimeout(()=>toast.classList.remove("show"),3200);
}

async function api(url,method="GET",body){
  const headers={};
  if(token()) headers.Authorization=`Bearer ${token()}`;
  if(body!==undefined && !(body instanceof FormData) && !(body instanceof URLSearchParams)){
    headers["Content-Type"]="application/json";
    body=JSON.stringify(body);
  }
  let response;
  try {response=await fetch(url,{method,headers,body});}
  catch {throw Error(t("error"));}
  if(response.status===204) return;
  const payload=await response.json();
  if(!response.ok){
    if(response.status===401 && url!=="/auth/login") sessionStorage.removeItem(tokenKey);
    const message=typeof payload.detail==="string"&&words[payload.detail]?t(payload.detail):
      response.status===422?t("invalid"):t("error");
    const error=Error(message);
    error.status=response.status;
    throw error;
  }
  return payload;
}

function askLogin(){
  if(user) return true;
  location.href=`/login?next=${encodeURIComponent(location.pathname+location.search)}`;
  return false;
}

function updateCount(cart){
  document.querySelector("#cart-count").textContent=cart.items.reduce((n,item)=>n+item.quantity,0);
}
function options(values,current){
  return values.map(([k,label])=>`<option value="${e(k)}"${String(k)===String(current)?" selected":""}>${e(label)}</option>`).join("");
}
function input(label,name,{type="text",value="",required=true,attrs=""}={}){
  return `<label class="field">${t(label)}<input name="${name}" type="${type}" value="${e(value)}" ${required?"required":""} ${attrs}></label>`;
}
function select(label,name,values,current){
  return `<label class="field">${t(label)}<select name="${name}">${options(values,current)}</select></label>`;
}
function textarea(label,name,value=""){
  return `<label class="field">${t(label)}<textarea name="${name}" rows="3" required maxlength="2000">${e(value)}</textarea></label>`;
}
const back=()=>`<a class="breadcrumb" href="/catalog">${t("catalog")}</a>`;
const price=p=>`<span class="price">${money(p.price)}</span>${p.old_price?`<s class="old">${money(p.old_price)}</s>`:""}`;
function card(p,remove=false){
  return `<article class="card"><a class="card-image" href="/product/${p.id}"><img src="${e(p.image)}" alt="${local(p)}" loading="lazy">
  ${p.old_price?`<span class="badge">−${Math.round(100*(p.old_price-p.price)/p.old_price)}%</span>`:""}</a>
  <div class="card-body"><small>${p.min_age}+ · ${t("stock")} ${p.stock}</small><h3><a href="/product/${p.id}">${local(p)}</a></h3>
  <div>${price(p)}</div><button data-action="add" data-id="${p.id}" ${p.stock?"":"disabled"}>${t(p.stock?"add":"sold")}</button>
  ${remove?`<button class="secondary" data-action="unfavorite" data-id="${p.id}">${t("unfavorite")}</button>`:""}</div></article>`;
}
const grid=(items,remove=false)=>items.length?`<div class="grid">${items.map(p=>card(p,remove)).join("")}</div>`:`<p class="empty">${t("none")}</p>`;
function heading(key,link){
  return `<div class="section-head"><h2>${t(key)}</h2>${link?`<a href="${link}">${t("all")}</a>`:""}</div>`;
}
async function home(){
  const [cats,popular,latest,sale]=await Promise.all([
    api("/api/categories"),api("/api/products?collection=popular&limit=4"),api("/api/products?limit=4"),
    api("/api/products?collection=sale&limit=4"),
  ]);
  const images=["rings","bear","blocks","truck","doll","game","rc","rattle"];
  const imagesByName={"Дамытушы ойыншықтар":images[0],"Жұмсақ ойыншықтар":images[1],"Конструкторлар":images[2],
    "Ойыншық машиналар":images[3],"Қуыршақтар":images[4],"Үстел ойындары":images[5],"Радиомен басқарылатын":images[6],
    "Сәбилерге арналған":images[7]};
  main.innerHTML=`<section class="hero"><div class="hero-copy"><span class="hero-tag">✦ Kids Planet</span>
    <h1>${t("hero")}</h1><p>${t("heroText")}</p><a class="button" href="/catalog">${t("browse")}</a></div>
    <img src="/static/images/hero.webp" alt=""></section>
    ${heading("categories","/catalog")}<div class="category-grid">${cats.map(c=>`<a class="category" href="/catalog?category=${c.id}">
    <img src="/static/images/${imagesByName[c.name]??"blocks"}.webp" alt="">${local(c)}</a>`).join("")}</div>
    ${heading("popular","/catalog?collection=popular")}${grid(popular.items)}
    ${heading("new","/catalog?sort=new")}${grid(latest.items)}
    ${heading("sale","/catalog?collection=sale")}${grid(sale.items)}`;
}
async function catalog(){
  const [cats,page]=await Promise.all([api("/api/categories"),api(`/api/products?${params}`)]);
  const collection=params.get("collection");
  const title=["popular","sale"].includes(collection)?collection:"catalog";
  const pageLink=n=>{const query=new URLSearchParams(params);query.set("page",n);return `/catalog?${e(query.toString())}`;};
  main.innerHTML=`<h1>${t(title)}</h1><form class="filters" data-form="filters">
    ${input("search","q",{value:params.get("q"),required:false,attrs:'maxlength="120"'})}
    ${select("category","category",[["",t("any")],...cats.map(c=>[c.id,c[ru?"name_ru":"name"]])],params.get("category")??"")}
    ${select("sort","sort",[["new",t("new")],["price_asc",t("asc")],["price_desc",t("desc")],["popular",t("popular")]],params.get("sort")??"new")}
    ${["min_price","max_price","age"].map((name,i)=>input(["min","max","age"][i],name,{type:"number",value:params.get(name),required:false,attrs:i===2?'min="0" max="18"':'min="0"'})).join("")}
    <div class="row"><button>${t("apply")}</button><a class="button secondary" href="/catalog">${t("clear")}</a></div></form>
    ${grid(page.items)}${page.pages>1?`<div class="pagination">${page.page>1?`<a class="button secondary" href="${pageLink(page.page-1)}">${t("prev")}</a>`:""}
    <span>${page.page} / ${page.pages}</span>${page.page<page.pages?`<a class="button secondary" href="${pageLink(page.page+1)}">${t("next")}</a>`:""}</div>`:""}`;
}
async function product(){
  const id=Number(path.split("/").pop());
  const [p,reviews,favorites]=await Promise.all([
    api(`/api/products/${id}`),api(`/api/products/${id}/reviews`),user?api("/api/favorites"):[],
  ]);
  const favorite=favorites.some(item=>item.id===id);
  const rating=reviews.length?(reviews.reduce((sum,r)=>sum+r.rating,0)/reviews.length).toFixed(1):null;
  main.innerHTML=`${back()}<article class="product-page"><img src="${e(p.image)}" alt="${local(p)}">
    <div><h1>${local(p)}</h1><p>${local(p,"description")}</p><p>${p.min_age} ${t("years")} · ${t("stock")} ${p.stock}</p>
    ${rating?`<p>★ ${rating} / 5 (${reviews.length})</p>`:""}<p>${price(p)}</p>
    <div class="row"><button data-action="add" data-id="${id}" ${p.stock?"":"disabled"}>${t(p.stock?"add":"sold")}</button>
    <button class="secondary" data-action="${favorite?"unfavorite":"favorite"}" data-id="${id}">${t(favorite?"unfavorite":"favorite")}</button></div></div></article>
    ${heading("reviews")}${reviews.length?reviews.map(r=>`<div class="review"><b>${e(r.author)} · ${"★".repeat(r.rating)}</b><p>${e(r.comment)}</p></div>`).join(""):`<p>${t("noReviews")}</p>`}
    ${user?`<form class="form panel" data-form="review" data-id="${id}">${select("rating","rating",[5,4,3,2,1].map(n=>[n,n]),5)}
    ${textarea("comment","comment")}<div class="form-error" role="alert" hidden></div><button>${t("save")}</button></form>`:`<a href="/login?next=${encodeURIComponent(path)}">${t("loginFirst")}</a>`}`;
}
function authPage(){
  const signup=path==="/register";
  const next=params.get("next");
  const alternate=signup?"/login":"/register";
  main.innerHTML=`<h1>${t(signup?"register":"login")}</h1><form class="form panel" data-form="${signup?"register":"login"}">
    ${signup?input("name","name",{attrs:'autocomplete="name" maxlength="100"'}):""}
    ${input("email","email",{type:"email",attrs:'autocomplete="email" maxlength="254"'})}
    ${input("password","password",{type:"password",attrs:signup?'autocomplete="new-password" minlength="8" maxlength="128"':'autocomplete="current-password" maxlength="128"'})}
    <div class="form-error" hidden role="alert"></div><div class="row"><button>${t(signup?"register":"login")}</button>
    <a href="${alternate}${next?`?next=${encodeURIComponent(next)}`:""}">${t(signup?"login":"register")}</a></div></form>`;
}
function cartLines(cart,editable){
  return cart.items.map(({id,product:p,quantity,subtotal})=>`<div class="cart-item"><a href="/product/${p.id}"><img src="${e(p.image)}" alt=""></a>
    <div><a href="/product/${p.id}"><b>${local(p)}</b></a><div class="muted">${money(p.price)} × ${quantity}</div>
    ${!p.active||quantity>p.stock?`<div class="form-error">${t("unavailable")}</div>`:""}</div>
    ${editable?`<form class="row quantity" data-form="quantity" data-id="${id}">${input("quantity","quantity",{type:"number",value:quantity,attrs:'min="1" max="999"'})}
    <button class="secondary" ${!p.active?"disabled":""}>${t("save")}</button><button class="danger" type="button" data-action="remove" data-id="${id}">${t("remove")}</button></form>`:""}
    <strong>${money(subtotal)}</strong></div>`).join("");
}
async function cartPage(){
  if(!askLogin())return;
  const cart=await api("/api/cart");
  updateCount(cart);
  const checkout=path==="/checkout";
  const available=cart.items.every(({product,quantity})=>product.active&&product.stock>=quantity);
  main.innerHTML=`<h1>${t(checkout?"checkout":"cart")}</h1>${!cart.items.length?`<p class="empty">${t("emptyCart")}</p><a class="button" href="/catalog">${t("browse")}</a>`:
    `<section class="panel">${cartLines(cart,!checkout)}<div class="row cart-total"><b>${t("total")} ${money(cart.total)}</b>
    ${!checkout&&available?`<a class="button" href="/checkout">${t("checkout")}</a>`:""}${checkout?`<a class="button secondary" href="/cart">${t("cart")}</a>`:""}</div></section>
    ${checkout&&available?`<form class="panel form" data-form="order">
    ${input("name","name",{value:user.name,attrs:'maxlength="100" autocomplete="name"'})}
    ${input("phone","phone",{type:"tel",attrs:'maxlength="25" autocomplete="tel" placeholder="+7 700 123 4567"'})}
    ${input("city","city",{attrs:'maxlength="100" autocomplete="address-level2"'})}
    ${input("address","address",{attrs:'maxlength="240" autocomplete="street-address"'})}
    ${input("promo","promo_code",{required:false,attrs:'maxlength="32"'})}
    <p class="muted">${t("payment")}</p><div class="form-error" hidden role="alert"></div><button>${t("place")}</button></form>`:""}`}`;
}
const statuses=["pending","confirmed","shipped","delivered"];
function orderCard(order,admin){
  return `<details class="order"${params.get("order")===String(order.id)?" open":""}><summary>${e(order.number)} · ${t(order.status)} · ${money(order.total)}</summary>
  <p>${e(new Intl.DateTimeFormat(lang,{dateStyle:"medium",timeStyle:"short"}).format(new Date(order.created_at)))}</p>
  <p>${e(order.name)} · ${e(order.city)}, ${e(order.address)}${admin?` · ${e(order.phone)}`:""}</p>
  <ul>${order.items.map(item=>`<li>${local(item)} × ${item.quantity} · ${money(item.price*item.quantity)}</li>`).join("")}</ul>
  ${order.discount?`<p>${t("discount")} ${money(order.discount)} (${e(order.promo_code)})</p>`:""}
  ${admin?`<form class="row" data-form="status" data-id="${order.id}">${select("sort","status",statuses.map(s=>[s,t(s)]),order.status)}<button>${t("save")}</button></form>`:""}</details>`;
}
async function account(){
  if(!askLogin())return;
  const [orders,items]=await Promise.all([api("/api/orders/my"),api("/api/favorites")]);
  main.innerHTML=`<h1>${t("profile")}</h1><div class="panel"><p><strong>${e(user.name)}</strong> · ${e(user.email)}</p><div class="row">
  ${user.role==="admin"?`<a class="button" href="/admin">${t("admin")}</a>`:""}<button class="secondary" data-action="logout">${t("logout")}</button></div></div>
  ${heading("history")}${orders.length?orders.map(o=>orderCard(o,false)).join(""):`<p>${t("noOrders")}</p>`}
  ${heading("favorites")}${grid(items,true)}`;
}

function adminEdit(type,value={}){
  const editor=document.querySelector("#editor");
  const category=type==="category";
  const names=input("name_kk","name",{value:value.name,attrs:`maxlength="${category?100:140}"`})+
    input("name_ru","name_ru",{value:value.name_ru,attrs:`maxlength="${category?100:140}"`});
  editor.innerHTML=`<form class="panel form" data-form="${type}" data-id="${value.id??""}"><h2>${t(value.id?"edit":"create")} · ${t(category?"category":"products")}</h2>
  ${names}${category?"":`
  ${select("category","category_id",adminData.categories.map(c=>[c.id,c[ru?"name_ru":"name"]]),value.category_id)}
  ${textarea("description_kk","description",value.description)}${textarea("description_ru","description_ru",value.description_ru)}
  <div class="form-grid">
  ${input("price","price",{type:"number",value:value.price,attrs:'min="0" max="100000000"'})}
  ${input("old_price","old_price",{type:"number",value:value.old_price,required:false,attrs:'min="1" max="100000000"'})}
  ${input("stock","stock",{type:"number",value:value.stock,attrs:'min="0" max="100000"'})}
  ${input("age","min_age",{type:"number",value:value.min_age,attrs:'min="0" max="18"'})}</div>
  <label class="row"><input type="checkbox" name="popular" ${value.popular?"checked":""}>${t("popular")}</label>
  ${input("image","file",{type:"file",required:!value.image,attrs:'accept="image/png,image/jpeg,image/webp"'})}<small>${t("image_help")}</small>
  <input type="hidden" name="image" value="${e(value.image)}">`}
  <div class="form-error" hidden role="alert"></div><div class="row"><button>${t("save")}</button><button class="secondary" data-action="cancel" type="button">${t("cancel")}</button></div></form>`;
  editor.querySelector("input").focus();
  editor.scrollIntoView({block:"start"});
}
let adminData;
async function adminPage(){
  if(!askLogin())return;
  if(user.role!=="admin")throw Error(t("admin_required"));
  const [categories,page,orders]=await Promise.all([
    api("/api/categories"),api("/api/products?limit=48"),api("/api/orders"),
  ]);
  const products=page.items.slice();
  for(let n=2;n<=page.pages;n++)products.push(...(await api(`/api/products?limit=48&page=${n}`)).items);
  adminData={categories,products};
  const list=(list,type)=>`<div class="admin-list">${list.map(item=>`<div class="row"><span><b>${local(item)}</b>
    ${type==="product"?` · ${money(item.price)} · ${t("stock")} ${item.stock}`:""}</span><div class="admin-actions">
    <button class="secondary" data-action="edit-${type}" data-id="${item.id}">${t("edit")}</button>
    <button class="danger" data-action="delete-${type}" data-id="${item.id}">${t("remove")}</button></div></div>`).join("")}</div>`;
  main.innerHTML=`<h1>${t("admin")}</h1><div class="row"><button data-action="edit-product" ${categories.length?"":"disabled"}>${t("create")} · ${t("products")}</button>
  <button class="secondary" data-action="edit-category">${t("create")} · ${t("category")}</button></div><div id="editor"></div>
  ${heading("products")}${list(products,"product")}${heading("categories")}${list(categories,"category")}
  ${heading("orders")}${orders.length?orders.map(o=>orderCard(o,true)).join(""):`<p>${t("noOrders")}</p>`}`;
}

const safeNext=()=>{
  const next=params.get("next")||"/account";
  const target=new URL(next,location.origin);
  return target.origin===location.origin&&next.startsWith("/")?target.pathname+target.search:"/account";
};
const routes={"/":home,"/catalog":catalog,"/cart":cartPage,"/checkout":cartPage,"/account":account,"/login":authPage,"/register":authPage,"/admin":adminPage};
const render=()=>path.startsWith("/product/")?product():routes[path]();
const actions={
  async add(id){if(askLogin()){updateCount(await api("/api/cart/items","POST",{product_id:id,quantity:1}));notify(t("added"));}},
  async favorite(id){if(askLogin()){await api(`/api/favorites/${id}`,"PUT");await render();notify(t("saved"));}},
  async unfavorite(id){await api(`/api/favorites/${id}`,"DELETE");await render();notify(t("saved"));},
  async remove(id){await api(`/api/cart/items/${id}`,"DELETE");await cartPage();notify(t("saved"));},
  async logout(){await api("/auth/logout","POST");sessionStorage.removeItem(tokenKey);location.href="/";},
  cancel(){document.querySelector("#editor").replaceChildren();},
};
for(const [type,route] of [["category","categories"],["product","products"]]){
  actions[`edit-${type}`]=id=>adminEdit(type,id?adminData[route].find(item=>item.id===id):{});
  actions[`delete-${type}`]=async id=>{
    if(!confirm(t("confirmRemove")))return;
    await api(`/api/${route}/${id}`,"DELETE");await adminPage();notify(t("saved"));
  };
}
main.addEventListener("click",async event=>{
  const button=event.target.closest("button[data-action]");
  if(!button)return;
  button.disabled=true;
  try{await actions[button.dataset.action](Number(button.dataset.id));}
  catch(error){notify(error.message);}
  finally{button.disabled=false;}
});
async function login(email,password){
  const result=await api("/auth/login","POST",new URLSearchParams({username:email,password}));
  sessionStorage.setItem(tokenKey,result.access_token);
  location.href=safeNext();
}
const forms={
  filters(data){
    const query=new URLSearchParams(Object.entries(data).filter(([,v])=>v!==""));
    if(params.has("collection"))query.set("collection",params.get("collection"));
    location.href=`/catalog?${query}`;
  },
  login(data){return login(data.email,data.password);},
  async register(data){await api("/auth/register","POST",data);await login(data.email,data.password);},
  async quantity({quantity},id){await api(`/api/cart/items/${id}`,"PATCH",{quantity:Number(quantity)});await cartPage();notify(t("saved"));},
  async order(data){
    const order=await api("/api/orders","POST",data);
    location.href=`/account?order=${order.id}`;
  },
  async review(data,id){await api(`/api/products/${id}/reviews`,"PUT",{...data,rating:Number(data.rating)});await product();notify(t("saved"));},
  async status(data,id){await api(`/api/orders/${id}`,"PATCH",data);await adminPage();notify(t("saved"));},
  async category(data,id){await api(`/api/categories${id?`/${id}`:""}`,id?"PUT":"POST",data);await adminPage();notify(t("saved"));},
  async product(data,id){
    const {file,...payload}=data;
    if(file.size){
      const form=new FormData();form.append("image",file);
      payload.image=(await api("/api/uploads","POST",form)).image;
    }
    for(const key of ["category_id","price","min_age","stock"])payload[key]=Number(payload[key]);
    payload.old_price=payload.old_price===""?null:Number(payload.old_price);
    payload.popular=payload.popular==="on";
    await api(`/api/products${id?`/${id}`:""}`,id?"PUT":"POST",payload);
    await adminPage();notify(t("saved"));
  },
};
main.addEventListener("submit",async event=>{
  const form=event.target;
  if(!form.dataset.form)return;
  event.preventDefault();
  const button=event.submitter;
  const errorBox=form.querySelector(".form-error");
  if(errorBox)errorBox.hidden=true;
  if(button)button.disabled=true;
  try{await forms[form.dataset.form](Object.fromEntries(new FormData(form)),Number(form.dataset.id));}
  catch(error){
    if(errorBox){errorBox.textContent=error.message;errorBox.hidden=false;}
    else notify(error.message);
  }
  finally{if(button)button.disabled=false;}
});

try{
  if(token()){
    try{user=await api("/auth/me");}
    catch(error){if(error.status!==401)throw error;}
    if(user){
      const link=document.querySelector("#account-link");
      link.href="/account";
      link.querySelector("[data-i]").textContent=t("profile");
      document.querySelector("#signup-link").hidden=true;
      updateCount(await api("/api/cart"));
    }
  }
  await render();
  if(path==="/account"&&params.has("order"))notify(t("placed"));
}catch(error){main.innerHTML=`<p class="page-error" role="alert">${e(error.message)}</p>${back()}`;}
})();