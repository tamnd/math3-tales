---
title: Chiếc máy nhả cúc áo
form: 2
quote: "Khiếu nại xin bỏ vào phễu. Quý khách sẽ nhận được một chiếc cúc."
by: "Chiếc máy ở cửa"
---

Chiếc máy ở cửa nuốt mũ của Oliver rồi nhả ra một chiếc cúc áo. Máy làm việc ấy rất trang trọng, chỉ quên nói cảm ơn. Oliver vốn chỉ định vào nhà kho của bà Weyla xem cho biết. Cậu ngỡ có nhầm lẫn gì, bèn đưa thử chiếc ô. Cậu được chiếc cúc thứ hai, giống hệt chiếc thứ nhất.

Nhà kho nằm cuối vườn. Bà Weyla cất ở đó mọi chiếc máy bà từng chế ra mà chưa tìm được chỗ dùng. Máy nào cũng có một cái phễu để bỏ đồ vào và một ngăn kéo để lấy đồ ra, nên máy nào cũng là một ánh xạ, tức là một quy tắc cho mỗi vật đúng một câu trả lời. Cô bé Alice đến đây với một mối lo. Truyện 2.1 bảo rằng một ánh xạ là **liên tục** nếu mỗi tập mở ở nơi đến có **ảnh ngược** mở: tô một mảng mở ở nơi đến thì những điểm đi tới mảng ấy cũng phải làm thành một tập mở. Phép thử ấy tốt, nhưng phải thử hết mọi tập mở. Một thành phố đầy ánh xạ sẽ giữ chân cô cho đến khi cô thành cụ cố.

Bà Weyla nhìn các kệ, nhìn từng ấy máy móc. Rồi bà nói câu dài nhất trong tuần: "Người ta chỉ thử từng viên gạch thôi."

## Hai chiếc máy khỏi phải thử

Chiếc máy ở cửa đổi thứ gì cũng ra đúng chiếc cúc ấy. Hãy tô một tập mở ở chỗ đồ ra. Nếu chiếc cúc nằm trong mảng sơn thì cả thế giới dẫn đến đó. Nếu không thì chẳng có gì dẫn đến. Ảnh ngược là tất cả hoặc là rỗng, mà danh sách tập mở nào cũng có hai tập ấy. Vậy ánh xạ chỉ có một giá trị, gọi là **ánh xạ hằng**, luôn liên tục, bất kể hai đầu là thế giới nào.

Chiếc máy thứ hai là niềm tự hào của cả nhà kho. Bỏ vào một chiếc găng, máy kêu ro ro mười lăm phút, rồi chiếc găng ấy chui ra. Đó là **ánh xạ đồng nhất**. Thứ gì đến mảng sơn thì trước đó đã ở trong mảng sơn, nên ảnh ngược của một tập mở là chính tập ấy.

Hai viên gạch thì chưa xây nổi một thành phố. Những viên khác nằm trên các kệ: máy cộng thêm một số cố định, máy nhân đôi, máy bình phương. Mỗi chiếc phải thử một lần, rồi từ đó về sau khỏi thử nữa.

![Hình 1. Hai viên gạch. Máy hằng trả lời "tất cả" hoặc "không gì cả", máy đồng nhất trả lời bằng chính mảng sơn.](figs/01-vi.svg)

::: {.verse}
**Lời chiếc máy ở cửa**

| Đưa mũ, tôi trả cúc,
| Đưa ô, cúc này đây.
| Đưa cả con cá voi,
| Vẫn một cúc vào tay.
|
| Tôi chẳng hề nhảy cóc,
| Cũng chẳng hề đổi lời.
| Đòi mũ ư? Xin chịu,
| Đã thành cúc cả rồi.
:::

## Máy này nối máy kia

Trên kệ bên cạnh có một chiếc máy nhân đôi mỗi số, $f(x)=2x$, và một chiếc máy cộng thêm ba, $g(x)=x+3$. Alice đặt phễu của máy sau ngay dưới ngăn kéo của máy trước. Giờ thì $3$ thành $6$, rồi $6$ thành $9$. Chiếc máy mới gọi là $g\circ f$, "trước $f$, sau $g$", và phải đọc từ phải sang, vì con số gặp $f$ trước. Thứ tự có ảnh hưởng: nếu đặt hai máy ngược lại thì $3$ đi ra thành $12$.

Cả hai máy đều liên tục, và chỉ cần thử các khoảng mở là biết. Nếu các số ra khỏi máy "cộng ba" làm thành một khoảng mở thì các số đã đi vào làm thành đúng khoảng ấy, lùi sang trái ba bước. Nếu các số ra khỏi máy "nhân đôi" làm thành một khoảng mở thì các số đã đi vào làm thành một khoảng ngắn bằng nửa. Lần nào ảnh ngược cũng là một khoảng mở. Nhưng cả bộ hai máy có phải thử riêng không? Alice tô các số nằm giữa $7$ và $11$ rồi hỏi ngược theo đường ống. Máy cuối phải trả lời trước.

![Hình 2. Con số đi từ trên xuống dưới, câu hỏi đi từ dưới lên trên. Mép đứt không thuộc khoảng.](figs/02-vi.svg)

$g$ đưa những số nào vào đó? Các số giữa $4$ và $8$. Vậy $f$ đưa những số nào vào quãng vừa rồi? Các số giữa $2$ và $4$. Câu trả lời thứ nhất là một tập mở vì $g$ liên tục, nên ta lại đem tập ấy hỏi $f$ được. Vậy với hai ánh xạ bất kỳ và tập mở $W$ bất kỳ ở đầu cuối:

$$(g\circ f)^{-1}(W)=f^{-1}\bigl(g^{-1}(W)\bigr).$$

Tập mở này chuyền câu hỏi cho tập mở kia. Những máy liên tục nối thành một hàng thì cả hàng liên tục, dài mấy cũng vậy, và không ai phải thử cả hàng.

Chiều ngược lại thì không đúng. Hãy nối người đưa thư thứ hai của truyện trước, người biến mất lúc 2 giờ, với chiếc máy ở cửa: ông đi trước, máy nhận chỗ ông đứng. Ông ấy rách, nhưng máy chỉ trả một chiếc cúc cho cả buổi chiều của ông, nên cả bộ vẫn liên tục. Cả bộ chạy tốt chưa chứng tỏ máy nào trong bộ cũng tốt.

## Nửa người đưa thư

Cũng có thể giao cho máy ít việc hơn. Nếu chỉ một phần $A$ của không gian $X$ được đi vào thì $A$ cần danh sách tập mở của riêng mình, và danh sách ấy lấy từ $X$: với mỗi tập mở $U$ của $X$, giữ lại phần $U\cap A$ nằm trong $A$. (Dấu $\cap$ chỉ phần chung của hai tập.) Ánh xạ liên tục vẫn liên tục trên một phần, vì các ảnh ngược chỉ bị cắt bớt theo đúng cách ấy.

Danh sách này có một điều bất ngờ: cùng một quãng thời gian, hỏi hai danh sách thì được hai câu trả lời. Hãy cắt buổi chiều của người đưa thư thứ hai tại 2 giờ, và gọi $B$ là phần từ 2 giờ đến 4 giờ, lấy cả hai đầu. Trong cả buổi chiều, quãng từ 2 giờ đến 2 giờ 30, *kể cả* lúc 2 giờ, không mở, vì ngay trước 2 giờ không còn khoảng nào thuộc quãng ấy. Trong $B$ thì quãng ấy mở. Trước 2 giờ chẳng có gì thuộc $B$, nên cũng chẳng thiếu gì.

![Hình 3. Cùng một quãng thời gian, không mở trong cả buổi chiều mà mở trong phần B. Mép liền thuộc tập, mép đứt không thuộc tập.](figs/03-vi.svg)

| Những thời điểm được đi vào | Người đưa thư thứ hai |
|---|---|
| từ 12 giờ trưa đến 2 giờ, không kể lúc 2 giờ | liên tục: ông đi bộ |
| từ 2 giờ đến 4 giờ, kể cả lúc 2 giờ | liên tục: ông đi bộ |
| cả buổi chiều | rách lúc 2 giờ |

Nửa nào cũng hoàn hảo, mà cả buổi thì rách. Nghe thấy "mở" hay "liên tục", lúc nào cũng phải hỏi thêm: trong không gian nào? Và thế là Alice có mối lo mới. Hai nửa tốt đã có thể ghép thành một cái hỏng, vậy khi nào mới được phép ghép?

## Cây cầu lỡ hẹn với chính mình

Sau nhà kho có một con suối chảy qua vườn, theo thước dây của Oliver thì rộng bốn mét, và bà Weyla đã đặt làm một cây cầu. Hai người thợ dựng cầu từ hai bờ. Nửa nào cũng khéo. Đến khi gặp nhau ở giữa suối thì nửa bên phải cao hơn nửa bên trái 54 xentimét, và hai người thợ đứng hai bên bậc chênh nhìn nhau, ai cũng đợi người kia lên tiếng trước.

![Hình 4. Tại giữa cầu, hai nửa cho hai độ cao. Sửa xong, hai nửa cho một độ cao.](figs/04-vi.svg)

Gọi $x$ là vị trí trên con suối. Nửa trái có độ cao $f(x)=1+\frac x2$ mét, với $x$ từ $0$ đến $2$. Nửa phải đáng lẽ có độ cao $g(x)=3-\frac x2$, với $x$ từ $2$ đến $4$. Tại giữa cầu $f(2)=2$ và $g(2)=2$. Nhưng nửa phải lúc mới dựng cho $2{,}54$, thành ra vị trí $2$ có tới hai độ cao. Ánh xạ thì mỗi điểm chỉ có một câu trả lời, nên cây cầu này thậm chí chưa phải là một ánh xạ.

Hai người thợ cưa suốt một buổi chiều, và hai nửa cầu khớp nhau ở chỗ chung duy nhất của hai nửa. Vậy cả cây cầu đã liên tục chưa? Để trả lời, dùng tập đóng tiện hơn tập mở. Một tập là đóng nếu phần còn lại mở, và ánh xạ liên tục nếu mỗi tập đóng có ảnh ngược đóng. Alice chọn các độ cao từ $1{,}5$ đến $1{,}8$, lấy cả hai đầu. Trên nửa trái đó là các vị trí từ $1$ đến $1{,}6$, trên nửa phải là các vị trí từ $2{,}4$ đến $3$. Trên cả cây cầu thì lấy cả hai đoạn, mà hai tập đóng gộp lại vẫn đóng. Nói chung, nếu $h$ là ánh xạ trên cả cây cầu và $F$ là một tập đóng thì (dấu $\cup$ gộp hai tập lại)

$$h^{-1}(F)=f^{-1}(F)\cup g^{-1}(F).$$

Trong lý lẽ này có một cái bẫy, và người đưa thư thứ hai mắc đúng bẫy ấy. Hãy cắt buổi chiều của ông thành phần trước 2 giờ, không kể lúc 2 giờ, và phần từ 2 giờ trở đi. Lúc nào ông ở quãng từ cổng đến nhà số 2, kể cả hai đầu? Câu trả lời là toàn bộ phần thứ nhất. Xét riêng trong phần ấy thì tập này đóng, vì chẳng còn sót lại gì. Xét trong cả buổi chiều thì không đóng, vì phần còn lại bắt đầu từ đúng 2 giờ, mà ngay trước 2 giờ không còn khoảng nào thuộc phần ấy. Vậy một tập đóng trong một phần chưa chắc đã đóng trong cả không gian. Muốn chắc thì chính phần ấy phải đóng, và hai nửa cầu đúng là như vậy: nửa nào cũng có đủ đầu mút tại $2$.

Đó là **bổ đề ghép**: nếu hai phần đóng phủ kín không gian, trên mỗi phần có một ánh xạ liên tục, và hai ánh xạ ấy bằng nhau ở chỗ hai phần chồng lên nhau, thì ghép lại ta được một ánh xạ liên tục.

## Cây cầu bằng bụi

"Vậy cháu sẽ ghép từ những mảnh thật nhỏ," Oliver nói, "cho khỏi phải khiêng nặng."

Ba mảnh đóng thì được, ba trăm mảnh cũng được. Oliver còn đi xa hơn. Cậu muốn dùng những tấm ván mỏng như một điểm, mỗi vị trí trên suối một tấm. Một điểm là một tập đóng. Ánh xạ trên một điểm thì không thể rách, vì có ai bên cạnh đâu mà rách rời. Không tấm nào chồng lên tấm nào, nên chẳng có gì phải khớp. Điều kiện nào cũng được thỏa mãn, và muốn đặt tấm ván nào cao thấp ra sao cũng được. Thứ Oliver dựng nên là một đám bụi. Quy tắc nào cũng ghép được từ những tấm ván như thế, kể cả quy tắc lộn xộn nhất, nhưng chẳng ai gọi thứ ghép ra là cây cầu.

![Hình 5. Bên trái là vô số mảnh đóng, mỗi mảnh một điểm. Bên phải là các mảnh mở, chồng lên nhau và bằng nhau ở chỗ chồng.](figs/05-vi.svg)

Lý do nằm trong danh sách. Hữu hạn tập đóng gộp lại vẫn đóng, còn vô hạn tập đóng gộp lại thì có thể không. Tập mở không chịu giới hạn ấy, gộp bao nhiêu cũng vẫn mở. Vậy với các mảnh mở, dùng bao nhiêu mảnh tùy thích, miễn là chúng bằng nhau ở chỗ chồng lên nhau. Quanh mỗi điểm có một mảnh chứa điểm ấy *cùng với một khoảng nhỏ quanh nó*, và trong khoảng ấy ta chỉ gặp một ánh xạ đã thử rồi.

| Các mảnh | Nếu khớp nhau, ghép lại có liên tục không? |
|---|---|
| hai mảnh đóng, hoặc hữu hạn mảnh đóng | có |
| các mảnh mở, bao nhiêu cũng được | có |
| vô hạn mảnh đóng | không phải lúc nào cũng được: cây cầu bằng bụi |
| một mảnh thiếu đầu mút, một mảnh đủ | không phải lúc nào cũng được: người đưa thư thứ hai |

## Chỉ cần hai loại tia

Trời đổ mưa, và mọi người nhìn lên mái nhà kho. Mái có hai dốc. Giả sử cả hai dốc cứ kéo dài mãi thì trên mỗi vị trí, dốc trái có độ cao $f(x)$, dốc phải có độ cao $g(x)$, và mái nhà luôn là dốc thấp hơn. Mái ấy có liên tục không? Trả lời được mà không cần cắt đôi mái ở nóc.

Với ánh xạ $m$ có giá trị là số, ta có một phép thử nhỏ hơn. Khoảng mở từ $a$ đến $b$ là phần chung của hai **tia** kéo dài mãi: mọi số lớn hơn $a$, và mọi số nhỏ hơn $b$. Ảnh ngược tôn trọng phần chung, nên chỉ cần hỏi ở đâu $m$ lớn hơn $a$ và ở đâu $m$ nhỏ hơn $b$. Một **cơ sở** là bộ tập mở mà gộp lại thì được mọi tập mở khác, như các khoảng mở trên đường thẳng. Các tia là một bộ còn nhỏ hơn: lấy phần chung của vài tia trước đã, rồi mới được cơ sở. Bộ như thế gọi là một **tiền cơ sở**.

Giờ thử với mái nhà. Độ cao của mái là số bé trong hai số. Số bé vượt $1{,}5$ khi *cả hai* số cùng vượt, và nằm dưới $1{,}5$ khi có *ít nhất một* số nằm dưới.

![Hình 6. Mái nhà là dốc thấp hơn trong hai dốc. Mái cao trên 1,5 ở nơi cả hai dốc đều trên 1,5, và dưới 1,5 ở nơi ít nhất một dốc dưới 1,5.](figs/06-vi.svg)

Cả hai tập đều mở, vì phần chung của hai tập mở là mở, mà hai tập mở gộp lại cũng mở. Với mọi độ cao khác, với hai hàm liên tục bất kỳ, trên không gian nào cũng vậy. Không cần vẽ hình, và cũng không cần biết cái nóc chạy theo đường nào. Lúc ấy Alice nhận ra mình đã thấy mái nhà này ở đâu rồi. Đó chính là cây cầu.

## Con đường đã đi

![Hình 7. Cách dựng một ánh xạ liên tục lớn từ những ánh xạ nhỏ.](figs/07-vi.svg)

Hai người thợ vừa thu dọn đồ nghề vừa hát, vì họ được trả công theo cây cầu chứ không theo giờ.

::: {.verse}
**Bài hát thợ cầu**

| Máy hay nối với máy hay,
|     Hỏi từ máy cuối, hỏi ngay về đầu.
| Đôi bờ hai nửa bắc cầu,
|     Giữa dòng khớp lại, trước sau một đà,
| Ung dung cất bước đi qua.
|     Ai đem bụi gỗ rắc ra thay cầu,
| Hạt nào cũng tốt như nhau,
|     Mà người bước xuống, sông sâu đón chào.
:::

Oliver vẫn đứng ở cửa. Cậu muốn lấy lại chiếc mũ. Cậu đưa chiếc cúc ra, lúc đầu lễ phép, sau thì ấn mạnh, nhưng máy không có ngăn kéo cho chiều ấy, mà cũng chẳng trách được. Mũ, ô và cả một chiếc ủng đều đã thành cùng một chiếc cúc. Gặp chiếc máy kia thì cậu đã có lại mũ, khỏi phải nói một lời. Vậy là có những ánh xạ liên tục gỡ lại được, và có những ánh xạ thì không. Trên chiếc bàn dài của bà Weyla, chiếc cốc đất sét vẫn đang đợi bên chiếc nhẫn. Từ chiếc cốc có thể đi đến chiếc nhẫn, rồi lại đi về được không?

## Bí mật toán học

> Cho $X$, $Y$ và $Z$ là các không gian tô pô.
>
> **Những viên gạch:** mọi ánh xạ hằng $X\to Y$ và ánh xạ đồng nhất $X\to X$ đều liên tục.
>
> **Hợp thành:** nếu $f:X\to Y$ và $g:Y\to Z$ liên tục thì $g\circ f:X\to Z$ cũng liên tục, trong đó $(g\circ f)(x)=g(f(x))$.
>
> **Hạn chế:** các tập mở của một phần $A\subseteq X$ là các tập $U\cap A$ với $U$ mở trong $X$. Ánh xạ liên tục vẫn liên tục trên $A$. Cũng có thể thu nhỏ nơi đến, miễn là mọi giá trị vẫn nằm trong đó.
>
> **Bổ đề ghép** (nhiều sách gọi là bổ đề dán): cho $X=A\cup B$ với $A$ và $B$ đóng, cho $f:A\to Y$ và $g:B\to Y$ liên tục với $f=g$ trên $A\cap B$. Khi ấy ánh xạ $h$ bằng $f$ trên $A$ và bằng $g$ trên $B$ là liên tục. Điều này cũng đúng với hữu hạn phần đóng, và với một họ phần mở bất kỳ.
>
> **Phép thử bằng tiền cơ sở:** $f:X\to Y$ liên tục khi và chỉ khi $f^{-1}(S)$ mở với mọi tập $S$ của một tiền cơ sở của $Y$. Với $Y=\mathbb R$, chỉ cần các tập $\{f>a\}$ và $\{f<b\}$ mở với mọi số $a$ và $b$.

Cách đọc các ký hiệu: $A\cup B$ là tất cả những gì nằm trong $A$, trong $B$ hoặc trong cả hai, còn $A\cap B$ là những gì nằm trong cả hai. Tập $\{f>a\}$ gồm các điểm $x$ của $X$ có $f(x)>a$. Đường thẳng gồm mọi số, với các tập mở thường dùng, là $\mathbb R$. Hàm lớn hơn và hàm nhỏ hơn trong hai hàm viết là $\max(f,g)$ và $\min(f,g)$, và nếu $f$ và $g$ liên tục thì hai tập sau đây mở:

$$\begin{gathered}\{\min(f,g)>a\}=\{f>a\}\cap\{g>a\},\\ \{\min(f,g)<b\}=\{f<b\}\cup\{g<b\}.\end{gathered}$$

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ánh xạ hằng, ánh xạ đồng nhất | Đưa mũ được cúc, đưa găng được găng | Những viên gạch không ai phải thử |
| Hợp thành | Máy cuối trả lời trước | Nối máy dài bao nhiêu cũng khỏi thử lại |
| Hạn chế | Nửa buổi chiều của người đưa thư | Xét một phần, với tập mở của phần ấy |
| Bổ đề ghép | Hai nửa cầu có một độ cao ở giữa | Cho một ánh xạ theo từng mảnh |
| Khi nào không ghép được | Cây cầu bằng bụi | Nhớ hai chữ "đóng" và "hữu hạn" |
| Các tia | Mái nhà trên và dưới 1,5 | Thử các hàm có giá trị là số |

## Thử nghĩ xem

1. Một con đường có độ cao $x$ khi $x\le0$ và $x^2$ khi $x\ge0$. Con đường có liên tục không? Nếu phần sau là $x^2+1$ thì có gì khác?
2. Trong nhà búp bê của truyện 2.1, các tập mở là $\varnothing$, $\{a\}$, $\{a,b\}$ và $\{a,b,c\}$. Những tập nào mở trong phần $\{b,c\}$? Các tập ấy có mở trong cả ngôi nhà không?
3. Xét dốc *cao hơn* trong hai dốc, $\max(f,g)$: ở đâu hàm này lớn hơn $a$, ở đâu nhỏ hơn $b$? Hàm ấy có liên tục không?

::: {.answers}
**Lời giải.** 1. Có. Cả hai phần đều là tập đóng, công thức nào cũng liên tục, và tại điểm chung duy nhất là $0$ cả hai đều cho $0$. Với $x^2+1$ thì điểm $0$ có hai độ cao $0$ và $1$, nên đó không phải là ánh xạ. Giữ độ cao $0$ hay độ cao $1$ thì con đường cũng có một bậc hẫng. 2. Cắt mỗi tập mở theo $\{b,c\}$, ta được $\varnothing$, $\{b\}$ và $\{b,c\}$. Trong cả ngôi nhà thì cả $\{b\}$ lẫn $\{b,c\}$ đều không mở. 3. Hàm ấy lớn hơn $a$ ở nơi ít nhất một hàm lớn hơn $a$, và nhỏ hơn $b$ ở nơi cả hai hàm đều nhỏ hơn $b$. Tập đầu là hai tập mở gộp lại, tập sau là phần chung của hai tập mở. Cả hai đều mở, nên hàm ấy liên tục.
:::

## Ghi chú lịch sử

**Năm mươi tư xentimét.** Ở Laufenburg, bên sông Rhine, Đức và Thụy Sĩ cùng xây một cây cầu từ hai phía. Thụy Sĩ tính độ cao theo mực nước Địa Trung Hải, Đức tính theo mực nước Biển Bắc, và hai mực ấy chênh nhau 27 xentimét. Người ta đã biết trước và định sửa cho khớp. Nhưng phía Thụy Sĩ đáng lẽ phải nâng lên thì lại bị hạ xuống 27 xentimét, nên hai nửa cầu lệch nhau 54 xentimét. Lỗi được phát hiện vào tháng 12 năm 2003, và một năm sau cầu vẫn khánh thành đúng hẹn. Bên nào cũng xây tốt. Chỗ sai chính là điều kiện của bổ đề ghép tại nơi gặp nhau: một vị trí, một độ cao.

*Nguồn: SRF, bài kiểm chứng "5 Technik-Fails: Von der Panta Rhei bis zur Hochrheinbrücke".*
