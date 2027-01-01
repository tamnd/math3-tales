---
title: Tấm ván trên tuyết
form: 2
quote: "Ai đứng lên tôi, tôi cũng chẳng ngại. Chỉ xin trước đó hãy kê tôi cho tử tế."
by: "Một tấm ván, tấm thứ ba từ trái sang, sau căn nhà gỗ"
---

Tuyết vừa êm vừa ướt, và vì tuyết ướt nên ông Edmund bán ván để ngồi.

Ván dựng thành chồng sau cánh cửa. Tấm nào cũng có con dấu VỪA KHÍT, vì ông Edmund thử từng tấm một. Trên sườn dốc thoai thoải sau nhà có cắm một cái cọc. Ông kê tấm ván sát chân cọc rồi nhìn khe hở giữa gỗ và tuyết. Càng gần cọc khe càng hẹp, đến chân cọc thì khe bằng $0$. Thế là ông đóng dấu. Mỗi tấm ông thử hai lần, và chưa tấm nào bị trượt.

Giáo sư Abel mua một tấm, ngồi xuống bên cọc và ngắm cảnh.

"Cứ ghé mắt cho thật gần," ông nói, "thì sườn dốc trơn tru nào cũng trông như một tấm..." Câu nói đứt ngang ở đó, vì ông đã trôi mất, cả người lẫn ván. Mấy chữ còn lại vọng lên từ mãi phía dưới.

Ông leo trở lại, tuyết đầy hai ống tay áo, và đổ lỗi cho tấm ván. Nhưng tấm ván có đóng dấu hẳn hoi. Thế nào mới gọi là một tấm ván vừa khít với sườn dốc?

## Một sườn dốc tính được

Ông Edmund đã đo khoảnh đất sau nhà. Sườn dốc này có bản đồ riêng, góc hàng rào là $(0;0)$. Mỗi đơn vị chiều ngang là mười mét, $x$ tính về đông, $y$ tính về bắc. Độ cao tính bằng mét thì đơn giản:

$$\text{độ cao tại }(x;y)=x\,y$$

Cọc cắm ở $(2;1)$, chỗ ấy cao $2$ mét. Từ cọc đi thêm $h$ đơn vị về đông và $k$ đơn vị về bắc, ta đến độ cao $(2+h)(1+k)$. Chẳng hạn với bước $(0{,}1;\ 0{,}1)$, độ cao là $2{,}1\cdot1{,}1=2{,}31$ mét.

Muốn tả một tấm ván phẳng kê ở chân cọc, chỉ cần nói hai độ dốc của nó. Tấm ván của giáo sư có độ cao $2+h+k$: cứ thêm một đơn vị về đông thì lên một mét, thêm một đơn vị về bắc cũng lên một mét. Trong chồng còn một tấm khác, độ cao $2+h+2k$, cứ thêm một đơn vị về bắc thì lên hai mét. Hình 1 vẽ tấm thứ hai này.

![Hình 1. Sườn dốc sau nhà với tấm ván thứ hai, 2 + h + 2k, kê ở cọc S, và bản đồ. Những đường mảnh trên bản đồ là đường mức của mặt tuyết, những đường thẳng màu xanh là đường mức của tấm ván. Góc đông bắc và góc tây nam của ván nằm dưới tuyết, nên hình bên trái chỉ vẽ bằng nét đứt.](figs/01-vi.svg)

## Cách thử của ông Edmund và cách thử của Alice

Ta đi về đông bắc, sang đông bao nhiêu thì lên bắc bấy nhiêu, và xem tấm ván của giáo sư. Khe hở là hiệu của hai độ cao.

| Bước | Độ cao của tuyết | Độ cao của ván | Khe hở | Khe hở chia cho khoảng cách |
|---|---:|---:|---:|---:|
| (1; 1) | 6 | 4 | 2 | 1,414 |
| (0,1; 0,1) | 2,31 | 2,2 | 0,11 | 0,778 |
| (0,01; 0,01) | 2,0301 | 2,02 | 0,0101 | 0,714 |

Xưa nay ông Edmund chỉ nhìn cột thứ tư. Các số ở đó tiến về $0$, và ông đóng dấu. Nhưng tấm ván nào chạm chân cọc thì cột ấy cũng tiến về $0$, kể cả tấm dựng đứng như cái thang. Khe hẹp lại là vì ta lại gần, tấm ván chẳng có công gì.

Alice hỏi khác: so với khoảng cách đến cọc thì khe hở lớn bao nhiêu? Theo Pythagoras, bước $(0{,}1;\ 0{,}1)$ dài khoảng $0{,}1414$, và $0{,}11$ chia cho $0{,}1414$ được khoảng $0{,}778$. Đó là cột cuối, và cột này không tiến về $0$. Các số dừng lại gần $0{,}707$. Giữa gỗ và tuyết còn lại một khe hình cái nêm, lại gần mấy nó cũng không chịu khép. Ngồi trên một cái nêm thì phải trượt thôi.

Giờ đến tấm ván kia:

| Bước | Độ cao của tuyết | Độ cao của ván | Khe hở | Khe hở chia cho khoảng cách |
|---|---:|---:|---:|---:|
| (1; 1) | 6 | 5 | 1 | 0,707 |
| (0,1; 0,1) | 2,31 | 2,30 | 0,01 | 0,0707 |
| (0,01; 0,01) | 2,0301 | 2,03 | 0,0001 | 0,00707 |

Khoảng cách còn một phần mười thì khe hở còn một phần trăm. Vì thế cột cuối tiến về $0$: cái nêm khép lại. Ở sườn dốc khác, khe hở không nhất thiết phải còn một phần trăm. Chỉ cần nó thu lại nhanh hơn khoảng cách, nhanh đến mức cột cuối tiến về $0$.

![Hình 2. Nhát cắt về đông bắc qua chân cọc, nhìn bằng mắt thường, qua kính phóng to 10 lần và qua kính phóng to 100 lần. Đường đen là tuyết. Tấm ván sai thì qua kính nào cũng còn nguyên cái nêm. Tấm ván đúng và mặt tuyết nhập thành một đường.](figs/02-vi.svg)

Vậy khe hở nhỏ thôi chưa đủ. Nó phải nhỏ **so với khoảng cách**. Ông Edmund viết câu ấy lên tường.

::: {.verse}
**Bí quyết chọn ván**

| Chạm vào tuyết có gì hay?
| Cái thang dựng đứng xưa nay chạm hoài.
| Bước ra một bước cho dài,
| Cúi nhìn khe hở, đo vài ba nơi.
| Bước thu còn một phần mười,
| Khe thu cũng vậy, xin mời cất kho.
| Khe thu nhanh hẳn, khỏi lo:
| Ván này vừa khít, ngồi cho tới chiều.
:::

## Mọi lối đi cùng một lúc

Nhưng đó mới là một hướng. Con kiến trong 4.2 đã dạy mọi người cẩn thận. Chẳng lẽ phải thử cả hướng bắc, rồi mọi hướng khác, rồi mọi lối đi cong?

Chỉ một phép tính là đủ cho tất cả:

$$(2+h)(1+k)=\underbrace{2+h+2k}_{\text{tấm ván}}+\underbrace{h\,k}_{\text{khe hở}}$$

Độ cao của sườn dốc này chính là diện tích của một hình chữ nhật, và hình vẽ cho thấy từng phần là gì.

![Hình 3. Độ cao xem như diện tích. Hình chữ nhật có hai cạnh 2 và 1. Khi hai cạnh dài thêm h và k, có thêm hai dải h · 1 và 2 · k. Đó là phần của tấm ván. Góc nhỏ h · k là khe hở.](figs/03-vi.svg)

Vậy sau bước $(h;k)$ bất kỳ, khe hở đúng bằng $hk$. Gọi $d$ là khoảng cách $\sqrt{h^2+k^2}$ từ cọc đến chỗ ta đứng. Bỏ dấu đi thì cả $h$ lẫn $k$ đều không lớn hơn $d$. Vì thế khe hở không quá $d\cdot d$, và chia cho khoảng cách thì không quá $d$.

Trong câu ấy không hề nhắc đến hướng. Trong vòng $0{,}01$ quanh cọc, cột cuối không bao giờ vượt quá $0{,}01$, dù là người đi về đông hay con kiến đi theo parabol. Tất cả có chung một chữ "gần", và đó là điều mà các mô hình trong 4.2 không làm được.

![Hình 4. Khe hở chia cho khoảng cách, theo 24 hướng. Với tấm ván đúng, ta chỉ thấy bốn đường xanh, vì nhiều hướng cho cùng một đường. Đường dốc nhất là hướng đông bắc, và tất cả cùng tiến về 0 trong vùng tô màu. Đường màu cam là tấm ván sai, cũng theo hướng đông bắc.](figs/04-vi.svg)

Bây giờ có thể nói đạo hàm là gì trên một sườn dốc có nhiều hướng. **Tấm ván vừa khít tại một chỗ nếu khe hở, chia cho khoảng cách đến chỗ ấy, tiến về 0 khi khoảng cách tiến về 0, và điều này đúng cho mọi lối đi cùng một lúc. Quy tắc cho biết tấm ván lên bao nhiêu, ở đây là $h+2k$, gọi là đạo hàm toàn phần tại chỗ ấy.** Sách còn gọi là vi phân toàn phần, có nơi gọi là đạo hàm Fréchet. Còn tấm ván vừa khít, hình dung thành cả một mặt phẳng, chính là **mặt phẳng tiếp xúc**, hay tiếp diện, của sườn dốc tại chỗ ấy.

## Chỉ có một tấm

Làm sao ông Edmund tìm ra hai độ dốc $1$ và $2$? Không cần thử hết tấm này đến tấm khác. Giả sử có một tấm vừa khít, và ta chỉ đi về đông. Khe hở trở nên rất nhỏ so với quãng đường. Vậy độ dốc của tuyết về đông và độ dốc của ván về đông không thể khác nhau, nếu không thì đã còn lại một cái nêm. Về bắc cũng thế.

Cho nên hai độ dốc của tấm ván vừa khít chính là hai đạo hàm riêng. Giữ $y$ đứng yên, độ cao $xy$ có độ dốc $y$, tại cọc là $1$. Giữ $x$ đứng yên, độ dốc là $x$, tại cọc là $2$. Tại mỗi chỗ có nhiều nhất một tấm ván vừa khít. Hai độ dốc cho biết phải thử tấm nào, còn cột cuối quyết định tấm ấy có vừa hay không.

Giờ cũng rõ vì sao định luật của Oliver đúng. Trên một tấm ván phẳng, các độ dốc cộng được với nhau: sang đông $0{,}6$ và lên bắc $0{,}8$ thì lên được $0{,}6\cdot1+0{,}8\cdot2=2{,}2$. Theo hướng này giữa ván và tuyết cũng không còn cái nêm nào, nên tuyết có cùng độ dốc $2{,}2$. Thì ra con dấu *Hai độ dốc biết hết mọi thứ* đúng ở mọi nơi có tấm ván vừa khít.

Có tấm ván như thế còn tính nhẩm được. $2{,}03\cdot1{,}02$ bằng bao nhiêu? Tấm ván trả lời: $2+0{,}03+2\cdot0{,}02=2{,}07$. Số đúng là $2{,}0706$.

## Chỗ không có tấm ván nào

Nếu có một tấm ván vừa khít thì tại chỗ ấy không có bước nhảy. Khi ta lại gần, ván tiến về độ cao của ván ở chân cọc, khe hở tiến về $0$, nên tuyết cũng tiến về đúng độ cao ấy. Hai mô hình trong 4.2 đều nhảy tại điểm giữa. Vậy ở đó không tấm ván nào vừa, có giấy chứng nhận cũng vô ích.

Chiều ngược lại thì không đúng. Chóp một túp lều không có bước nhảy nào. Cứ cho chóp lều tròn đều, và đi xa chóp một mét thì xuống một mét.

![Hình 5. Chóp lều T, cắt từ tây sang đông. Bên dưới tấm ván nằm ngang, khe hở bằng đúng khoảng cách. Nghiêng ván về một bên thì bên kia tệ hơn.](figs/05-vi.svg)

Dưới tấm ván nằm ngang, khe hở bằng khoảng cách, nên thương bằng $1$, cách chóp một mét hay một milimét cũng vậy. Nếu nghiêng ván cho sát hơn ở phía đông thì cái nêm ở phía tây lại rộng ra. Nghiêng kiểu gì thì trên một trong hai lối ấy, thương cũng không dưới $1$, mà chỉ một lối hỏng là đủ để loại tấm ván. Chóp lều không có tấm ván nào vừa khít.

Ván còn cộng được với nhau. Giả sử một tấm vừa với mặt đất, một tấm khác vừa với bề dày lớp tuyết mới rơi. Khi ấy tổng của hai tấm vừa với mặt tuyết mới, vì khe hở của tổng không quá tổng hai khe hở. Còn nếu một chỗ mang nhiều con số, ví dụ độ cao và nhiệt độ, thì mỗi số có một tấm ván riêng.

| Tại chỗ đang xét | Có tấm ván nào vừa không? |
|---|---|
| Hai độ dốc cho một tấm để thử, và khe hở chia cho khoảng cách tiến về 0 | có, và chỉ tấm ấy |
| Khe hở tiến về 0, nhưng khe hở chia cho khoảng cách thì không | không phải tấm này |
| Mặt đất nhảy bậc | không tấm nào |
| Mặt đất không nhảy bậc | phải thử mới biết |

## Con đường đã đi

![Hình 6. Hỏi tấm ván những gì, và hỏi theo thứ tự nào.](figs/06-vi.svg)

Ông Edmund lôi cả chồng ván ra. Ông cạo con dấu cũ và đóng con dấu mới lên từng tấm: VỪA KHÍT TẠI, kèm một dòng trống để điền chỗ. Bởi ở cọc bên cạnh, tại $(3;1)$, vẫn tấm ván ấy mà lại hở ra một cái nêm.

Ông còn chưa đóng xong thì một bà khách bước vào hỏi về khăn trải bàn. Bàn của bà hình tròn, còn khăn thì bốn cạnh đều thẳng, và bà muốn biết từng sợi chỉ trên khăn sẽ nằm ở đâu trên bàn. Một tấm ván cho mỗi chỗ một độ cao. Nhưng nếu một chỗ lại biến thành một chỗ khác thì làm thế nào?

## Bí mật toán học

> Cho $f$ gắn mỗi chỗ gần $\mathbf a=(a;b)$ với một số, và $\mathbf h=(h;k)$ là một bước có độ dài $\lVert\mathbf h\rVert=\sqrt{h^2+k^2}$.
>
> $f$ **khả vi** tại $\mathbf a$ nếu có hai số $p$ và $q$ sao cho
>
> $$\lim_{\mathbf h\to\mathbf 0}\frac{\bigl|f(\mathbf a+\mathbf h)-f(\mathbf a)-(ph+qk)\bigr|}{\lVert\mathbf h\rVert}=0$$
>
> Quy tắc tuyến tính $Df(\mathbf a)(h;k)=ph+qk$ là **đạo hàm toàn phần** của $f$ tại $\mathbf a$.
>
> **Nếu tồn tại thì đạo hàm toàn phần là duy nhất.** Khi đó $p=\frac{\partial f}{\partial x}(\mathbf a)$ và $q=\frac{\partial f}{\partial y}(\mathbf a)$, đạo hàm theo hướng của mỗi mũi tên $\mathbf u$ dài $1$ là $Df(\mathbf a)\mathbf u$, và $f$ liên tục tại $\mathbf a$.

Cách đọc các ký hiệu: $f(\mathbf a)+ph+qk$ là độ cao của tấm ván sau bước $\mathbf h$, và tử số là khe hở. $\mathbf h\to\mathbf 0$ nghĩa là bước ngắn dần theo bất kỳ kiểu nào, kể cả đi cong. $Df(\mathbf a)$ đọc là "đạo hàm của f tại a". "Khả vi" là tên gọi trong sách cho chỗ có tấm ván vừa khít. Nếu có nhiều hơn hai biến thì tấm ván có nhiều độ dốc hơn, mỗi biến một độ dốc. Có sách dùng chữ "đạo hàm toàn phần" cho đạo hàm dọc theo một con đường. Ở đây chữ ấy nói về cả tấm ván.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tấm ván vừa khít | Qua kính nào cái nêm cũng khép dần | Biết ở đó có đạo hàm hay không |
| Khe hở chia cho khoảng cách | Đường còn một phần mười, khe còn ít hơn hẳn một phần mười | Phân biệt chạm với vừa khít |
| Chỉ có một tấm | Hai độ dốc của tuyết cũng là của ván | Khỏi phải đi tìm |
| Không có bước nhảy vẫn chưa đủ | Chóp túp lều | Biết một chỗ không có tấm ván nào |

## Thử nghĩ xem

1. Tìm tấm ván cho độ cao $xy$ tại chỗ $(3;1)$. Sau bước $(h;k)$, khe hở là bao nhiêu?
2. Hãy chứng tỏ rằng với độ cao $x^2+y^2$ có một tấm ván vừa khít tại $(1;2)$. Hai độ dốc của ván là bao nhiêu, và khe hở là gì?
3. Một tấm ván chạm sườn dốc ở chân cọc. Sau một bước dài $0{,}1$, khe hở là $0{,}05$, sau một bước dài $0{,}01$, khe hở là $0{,}005$, và cứ thế tiếp tục. Tấm ván ấy có vừa khít không?

::: {.answers}
**Lời giải.** 1. $(3+h)(1+k)=3+h+3k+hk$. Tấm ván là $3+h+3k$, khe hở vẫn là $hk$. 2. $(1+h)^2+(2+k)^2=5+2h+4k+h^2+k^2$. Hai độ dốc là $2$ và $4$, khe hở là $h^2+k^2$, tức bình phương của khoảng cách. Chia cho khoảng cách thì còn lại chính khoảng cách, và số này tiến về $0$. 3. Không. Lần nào khe hở chia cho khoảng cách cũng bằng $0{,}5$, nên cái nêm vẫn còn đó.
:::

## Ghi chú lịch sử

**Một ý tưởng có nhiều chủ.** Năm 1912, Maurice Fréchet kể trong một bài báo rằng ông đã tìm được một định nghĩa tốt cho vi phân, trong đó mặt cong được so với mặt phẳng tiếp xúc của nó. Ông tưởng định nghĩa ấy là mới. Sau đó ông thấy nó trong một cuốn sách của Otto Stolz năm 1893 và một cuốn của James Pierpont năm 1905, và ông viết rằng năm 1910 W. H. Young là người đầu tiên chỉ ra hết những cái lợi của nó. Ông bảo bài báo của mình có thể bị coi là thừa, nhưng có định nghĩa ấy bằng tiếng Pháp thì vẫn có ích. Ngày nay, một trong những tên gọi của nó là "đạo hàm Fréchet".

*Nguồn: Maurice Fréchet, "Sur la notion de différentielle totale", Nouvelles annales de mathématiques, loạt 4, tập 12 (1912), trang 385 đến 403, Numdam.*
