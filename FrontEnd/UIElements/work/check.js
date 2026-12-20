const $=id=>document.getElementById(id),all=s=>[...document.querySelectorAll(s)],sections=all('section')
sections.forEach((s,i)=>jump.add(new Option((i+1)+' · '+s.dataset.title,i)))
function go(i){sections[Math.max(0,Math.min(i,sections.length-1))].scrollIntoView()}
jump.onchange=()=>go(+jump.value);prev.onclick=()=>go(+jump.value-1);next.onclick=()=>go(+jump.value+1)
onscroll=()=>jump.selectedIndex=Math.max(0,sections.filter(s=>s.getBoundingClientRect().top<150).length-1)
full.onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen?.()
let timer;function say(msg,undo=false){clearTimeout(timer);snack.hidden=false;snack.textContent=msg+' ';if(undo){let b=document.createElement('button');b.textContent='Undo';b.onclick=()=>say('Item restored');snack.append(b)}timer=setTimeout(()=>snack.hidden=true,4000)}
showpw.onchange=()=>pw.type=showpw.checked?'text':'password'
login.onsubmit=e=>{e.preventDefault();if(!email.validity.valid||pw.value.length<6){result.textContent='Enter a valid email and at least six password characters.';return}sign.disabled=true;result.textContent='Signing in…';setTimeout(()=>{result.textContent='Success! Demo complete.';sign.disabled=false;pw.value=''},950)}
platforms.innerHTML=['Android','iOS','Web'].map((x,i)=>'<div class=box style="background:'+['#eee8ff','#eef3fc','#fff'][i]+'"><h3>'+x+'</h3><label>Delivery date<input type=date></label><button style="background:'+['#62499a','#0562c8','#006755'][i]+';border-radius:'+ [28,12,5][i]+'px" onclick="say(this.previousElementSibling.firstElementChild.value||\'Choose a date first\')">Confirm date</button></div>').join('')
query.oninput=()=>matches.textContent=['Trail shoes','Running shoes','Bag'].filter(x=>x.toLowerCase().includes(query.value.toLowerCase())).join(' · ')||'No matches'
tabs.onclick=e=>{if(e.target.tagName!=='BUTTON')return;all('#tabs button').forEach(b=>b.setAttribute('aria-pressed',b===e.target));heading.textContent=e.target.textContent;crumb.textContent=heading.textContent+' / Products';product.textContent=({Home:'Trail shoes',Explore:'New arrivals',Profile:'Saved shoes'})[heading.textContent]}
dest.onclick=e=>{if(e.target.tagName==='BUTTON'){let x=e.target.textContent;frag.textContent=x+'Fragment';child.textContent=x==='Profile'?'ImageView + TextView':'RecyclerView → '+x+' rows'}}
let tick;busy.onclick=()=>{clearInterval(tick);bar.removeAttribute('value')};upload.onclick=()=>{clearInterval(tick);bar.value=0;tick=setInterval(()=>{bar.value+=5;if(bar.value===100){clearInterval(tick);say('Upload complete')}},120)}
sample.onclick=()=>say('Added to cart')
layout.onchange=()=>{let i=layout.selectedIndex;layoutName.textContent=['LinearLayoutManager','LinearLayoutManager · horizontal','GridLayoutManager','StaggeredGridLayoutManager','FrameLayout'][i];layoutText.textContent=['A vertical chat list places the next message below the previous one.','A horizontal carousel places items side by side.','A catalogue uses equal columns.','A photo gallery packs different heights into columns.','Children overlap in drawing order. Here each layer is offset to reveal the one underneath.'][i];tiles.style.cssText=['flex-direction:column','overflow:auto;align-items:center','display:grid;grid-template-columns:repeat(2,1fr)','display:block;columns:2','position:relative'][i];tiles.innerHTML=[...'ABCDEF'].map((x,j)=>'<div style="'+(i===3?'break-inside:avoid;margin-bottom:8px;height:'+[78,120,60,95,75,88][j]+'px':i===4?'position:absolute;width:52%;top:'+j*29+'px;left:'+j*7+'%':'')+'">'+x+'</div>').join('')};layout.onchange()
track.style.height='660000px'
let pool=Array.from({length:5},()=>track.appendChild(document.createElement('div')))
function render(){let first=Math.floor(feed.scrollTop/66);pool.forEach((el,k)=>{let n=first+(k-first%5+5)%5;el.className='item';el.hidden=n>=10000;el.style.display=el.hidden?'none':'flex';el.style.top=n*66+'px';el.innerHTML='<span class=avatar style="background:'+['#ade3cf','#ffd19a','#dad1ff','#b8ddff','#ffc3ce'][k]+'">'+ 'ABCDE'[k]+'</span>Contact '+(n+1)+'<span>Row '+(n+1)+'</span>'});stats.textContent='10,000 records · 5 holders · first visible contact '+(first+1);$('bind').textContent='Holder '+'ABCDE'[first%5]+' is now bound to contact '+(first+1)+'.'}
feed.onscroll=render;render()
function table(s){return '<div class=scroll><table>'+s.trim().split('\n').map((r,i)=>'<tr>'+r.split('|').map(c=>i?'<td>'+c+'</td>':'<th>'+c+'</th>').join('')+'</tr>').join('')+'</table></div>'}
function fill(id,s){$(id).innerHTML=table(s)}
fill('platformTable',`Feature|Android|iOS|Web
Devices|Phones and tablets|iPhone|Desktop, tablet and phone
Input|Touch and gestures|Touch and gestures|Mouse, keyboard and touch
Units|dp for layout, sp for text|Points|CSS px, rem, em, %
Development|Kotlin, Views or Compose|Swift, UIKit or SwiftUI|HTML, CSS and JavaScript`)
fill('structure',`Term|Responsibility|Example
Activity|Provides a window for interaction and participates in the Android lifecycle|MainActivity
Fragment|Manages a reusable portion of UI with its own lifecycle|ChatsFragment
View|Basic visible or interactive object|TextView
ViewGroup|Contains and arranges child views|ConstraintLayout
Intent|Message requesting an action from another component|Open a camera app
Context|Provides access to resources and system services|Read a translated string`)
fill('layouts',`Layout|Arrangement|Example
LinearLayout|Single row or column|Login fields
RelativeLayout|Relative to parent or siblings|Profile details
ConstraintLayout|Constraints between edges and anchors|Responsive dashboard
FrameLayout|Overlapping children|Text over photo
GridLayout|Rows and columns|Calculator
TableLayout|Table rows|Timetable
ScrollView|Vertical scrolling with one direct child|Long form
HorizontalScrollView|Horizontal scrolling|Category strip
CoordinatorLayout|Coordinated child behaviours|Collapsing toolbar`)
fill('parts',`Part|Job in the contact list
Data source|Supplies 10,000 contact records
Item layout|Defines the avatar and text positions for one row
ViewHolder|Keeps references to that row’s views
Adapter|Creates holders and binds records to them
LayoutManager|Decides which items to position and where
RecyclerView|Hosts scrolling and coordinates reuse`)
fill('compare',`Feature|RecyclerView|ListView|ScrollView
Typical use|Dynamic feed|Traditional vertical list|Short form or article
Reuse|ViewHolder recycling|Adapter can reuse views|No built-in row recycling
Arrangement|Vertical, horizontal, grid or staggered|Vertical|One child, often a layout
Large collections|Good fit|Supported|Usually inefficient`)
function ref(name,s,open=false){refs.insertAdjacentHTML('beforeend','<details '+(open?'open':'')+'><summary>'+name+'</summary>'+table(s)+'</details>')}
ref('Screen structure and collections',`Purpose|Android Views|iOS UIKit|Web
Screen management|Activity|UIViewController|Page or route
Window|Window|UIWindow|Browser viewport
Reusable section|Fragment|Child UIViewController|Component or section
Basic element|View|UIView|HTML element
Container|ViewGroup|UIView|div
Row or column|LinearLayout|UIStackView|Flexbox
Grid|GridLayout|UICollectionView|CSS Grid
Positioning|ConstraintLayout|Auto Layout|CSS layout
Scroll|ScrollView|UIScrollView|overflow auto
Dynamic list|RecyclerView|UITableView|Virtualised list
Dynamic grid|RecyclerView|UICollectionView|Virtualised grid
List item|Item view + ViewHolder|UITableViewCell or UICollectionViewCell|Row component
Card|CardView|Custom UIView|article with CSS
Embedded web|WebView|WKWebView (WebKit)|iframe`,true)
ref('Controls and media',`Purpose|Android Views|iOS UIKit|Web
Text|TextView|UILabel|p, span
Single-line input|EditText|UITextField|input
Multiline input|EditText multiline|UITextView|textarea
Button|Button|UIButton|button
Image|ImageView|UIImageView|img
Icon action|ImageButton|UIButton with image|button with icon
Multiple selection|CheckBox|Checkmark list|checkbox
Single selection|RadioGroup + RadioButton|Single checkmark list|radio group
On or off|Switch, ToggleButton|UISwitch|checkbox or switch
Dropdown|Spinner|UIPickerView or menu|select
Slider|SeekBar|UISlider|input range
Star rating|RatingBar|Custom control|Styled radio group
Search|SearchView|UISearchBar|input search
Date and time|DatePicker, TimePicker|UIDatePicker|input date or time
Video|VideoView|AVPlayerViewController (AVKit)|video`)
ref('Navigation and feedback',`Purpose|Android Views|iOS UIKit|Web
Top bar|Toolbar|UINavigationBar|header
Back stack|Navigation component|UINavigationController|Router and history
Main destinations|BottomNavigationView|UITabBarController|nav
Side menu|DrawerLayout + NavigationView|Sidebar|aside with nav
Related tabs|TabLayout|UISegmentedControl|Tab controls
Swipeable pages|ViewPager2|UIPageViewController|Carousel
Floating action|FloatingActionButton|Custom button|Positioned button
Extra options|BottomSheet|Sheet or action sheet|Menu or dialog
Confirm|AlertDialog|UIAlertController|dialog
Temporary message|Toast, Snackbar|Custom banner|Toast or status region
Known progress|ProgressBar|UIProgressView|progress
Loading|Indeterminate ProgressBar|UIActivityIndicatorView|Spinner
Pull to refresh|SwipeRefreshLayout|UIRefreshControl|Custom gesture or refresh button`)
ref('Web page anatomy',`HTML or CSS|Role
html|Root of the document
header, nav|Introduction and navigation
main, section|Primary content and related groups
h1 to h6|Heading levels
ul, ol, li|Unordered and ordered lists with items
table|Tabular data
footer|Closing information
Flexbox and Grid|One-dimensional and two-dimensional layout
JavaScript|Event handling, state changes and list virtualisation`)
ref('Modern declarative UI',`Purpose|Jetpack Compose|SwiftUI|React on the web
Reusable UI|Composable function|View|Function component
Vertical|Column|VStack|Flex column
Horizontal|Row|HStack|Flex row
Overlap|Box|ZStack|CSS positioning
Text|Text|Text|JSX text
Image|Image|Image|img
Action|Button|Button|button
Input|TextField|TextField|input
Vertical list|LazyColumn|List or LazyVStack|Virtualised list
Horizontal list|LazyRow|LazyHStack|Horizontal list
Grid|LazyVerticalGrid|LazyVGrid|CSS Grid with optional virtualisation
Navigation|Navigation Compose|NavigationStack|Router`)
$('filter').oninput=e=>{let q=e.target.value.toLowerCase().trim();all('#refs details').forEach((d,i)=>{let count=0;d.querySelectorAll('tr').forEach((r,j)=>{if(j){r.hidden=!r.textContent.toLowerCase().includes(q);if(!r.hidden)count++}});d.hidden=!count;d.open=!!q||!i})}
fill('sizes',`Practice guideline|Android|iOS|Web
Touch target|48 × 48 dp|44 × 44 pt|44 × 44 CSS px as a design goal
Body text|16 sp|17 pt|1 rem, often 16 px
Spacing increments|8 dp|4 or 8 pt|4 or 8 CSS px`)
chatsearch.oninput=()=>{chats.innerHTML=['Rahul|Hello, how are you?|10:30','Priya|Good morning|10:15','Amit|Assignment submitted|09:45','Neha|Thank you|09:30'].filter(x=>x.toLowerCase().includes(chatsearch.value.toLowerCase())).map(x=>{let [n,m,t]=x.split('|');return '<div class=row><span class=avatar>'+n[0]+'</span><div><b>'+n+'</b> · '+t+'<br>'+m+'</div></div><hr>'}).join('')||'No chats found'};chatsearch.oninput()
quiz.innerHTML=`How do UI and UX differ?|UI is what people interact with. UX covers the experience of completing a goal.
What makes a chat row a component?|It combines several elements into a reusable unit with different data.
Checkbox or radio button?|Checkboxes allow independent choices. A radio group allows one choice at a time.
When should you use a switch?|For a two-state setting such as notifications.
What is a FAB?|A floating action button highlights an important action such as Compose.
Snackbar or dialog?|A snackbar gives brief feedback and may offer Undo. A modal dialog asks for attention before continuing.
Padding or margin?|Padding is inside the boundary. Margin is outside.
What is a state?|A condition such as focused, pressed, selected or disabled.
Which guidelines do Android and Apple provide?|Material Design and the Human Interface Guidelines.
Why follow platform conventions?|Familiar interactions reduce the time needed to learn an app.
Can one Activity host several screens?|Yes. It can host destinations implemented with Fragments or composables.
Why recycle rows?|Rebinding reusable holders avoids creating a separate view for every record.
Which component binds data?|The RecyclerView adapter binds each record to its holder.
Who arranges the rows?|The LayoutManager controls item placement.`.split('\n').map((x,i)=>{let [q,a]=x.split('|');return '<details><summary>'+(i+1)+'. '+q+'</summary>'+a+'</details>'}).join('')
