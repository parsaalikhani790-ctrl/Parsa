// GOLDA ORGANIC shared cloud catalog. Products are stored in Cloudflare D1 via Pages Functions.
async function goldaRequest(url, options={}) {
  const response = await fetch(url, { ...options, headers: { 'Content-Type':'application/json', ...(options.headers||{}) } });
  const data = await response.json().catch(()=>({error:'پاسخ سرور قابل خواندن نیست.'}));
  if (!response.ok) throw new Error(data.error || `خطای سرور (${response.status})`);
  return data;
}
async function goldaAll(){
  const data=await goldaRequest('/api/products', {method:'GET', headers:{}});
  return Array.isArray(data.products)?data.products:[];
}
async function goldaSave(product){
  const data=await goldaRequest('/api/admin/products',{method:'POST',body:JSON.stringify(product)});
  return data.product||product;
}
async function goldaDelete(id){
  await goldaRequest('/api/admin/products',{method:'DELETE',body:JSON.stringify({id})});
}
function goldaEscape(s=''){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function goldaCard(p){return `<article class="product-card"><a href="product.html?id=${encodeURIComponent(p.id)}"><img src="${p.image||''}" alt="${goldaEscape(p.name)}"></a><div class="product-card-body"><h3>${goldaEscape(p.name)}</h3><p>${goldaEscape(p.short||'محصول طبیعی GOLDA ORGANIC')}</p><a class="gold-btn" href="product.html?id=${encodeURIComponent(p.id)}">مشاهده محصول</a></div></article>`}
async function goldaRenderCards(targetId,limit){const target=document.getElementById(targetId);if(!target)return;try{const all=await goldaAll();const items=limit?all.slice(0,limit):all;if(!items.length){target.innerHTML=`<div class="empty-products" style="grid-column:1/-1"><div class="symbol">✦</div><strong>به‌زودی محصولات گلدا اینجا قرار می‌گیرند</strong><p>هنوز محصولی ثبت نشده است.</p></div>`;return}target.innerHTML=items.map(goldaCard).join('')}catch(error){target.innerHTML=`<div class="empty-products" style="grid-column:1/-1">بارگذاری محصولات با مشکل روبه‌رو شد: ${goldaEscape(error.message)}</div>`}}
