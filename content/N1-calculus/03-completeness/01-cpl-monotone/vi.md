---
title: Mực nước không bao giờ tràn
form: 2
quote: "Nước ở âu thứ nhất dừng ở đâu thì dừng ở đó. Yêu cầu báo rõ chỗ ấy trước thứ Sáu."
by: "Văn phòng cảng, viết bằng mực đỏ"
---

Tờ khai có mười chín ô, ông Kolumm đã điền được mười tám. Ô thứ mười chín hỏi nước ở âu thứ nhất dừng lại ở độ cao nào. Ông viết "đâu đó", và Văn phòng cảng gửi trả tờ khai.

Ông Kolumm trông coi một dãy mười một âu nước xếp thành bậc thang bên bờ sông. Mỗi âu là một chiếc hộp đá có cửa ở hai đầu. Thuyền vào từ phía dưới, người ta cho nước chảy vào, thuyền nổi dần lên cho đến khi sang được âu kế trên. Ông người gầy, cổ tay áo lúc nào cũng lấm mực. Ông giải thích cho cô bé Alice, cậu bạn Oliver và Giáo sư Abel vì sao hôm nay chưa ai đi tiếp được. Ở âu thứ nhất, nước phải cho vào theo đúng sổ vận hành. Cứ mỗi giờ có một hồi chuông. Hồi chuông đầu ông cho vào một mét nước, hồi thứ hai một phần tư mét, hồi thứ ba một phần chín, và đến hồi thứ $n$ là $\frac1{n^2}$ mét. Trong sổ không có hồi chuông nào là hồi cuối. Sau mỗi hồi, ông lấy phấn vạch lên tường một vạch ngang mặt nước.

| Hồi chuông | Nước cho vào (m) | Độ cao của vạch (m) |
|---:|---:|---:|
| 1 | 1 | 1,000 |
| 2 | 1/4 | 1,250 |
| 3 | 1/9 | 1,361 |
| 4 | 1/16 | 1,424 |
| 5 | 1/25 | 1,464 |
| 10 | 1/100 | 1,550 |
| 100 | 1/10000 | 1,635 |

![Hình 1. Âu thứ nhất với vạch phấn của năm hồi chuông đầu. Mép tường cao 2 mét.](figs/01-vi.svg)

Không ai nói được nước dừng ở đâu, vậy làm sao biết chắc là nước sẽ dừng?

## Những vạch phấn chỉ đi một chiều

Các vạch phấn làm thành một **dãy** số: mỗi hồi chuông một số, $a_1,a_2,a_3$ và cứ thế không có số cuối. Nước đã vào âu thứ nhất thì không chảy ra, nên vạch sau ít nhất cũng cao bằng vạch trước. Một dãy như vậy gọi là dãy **tăng**. Xin để ý, ở đây *tăng* chỉ có nghĩa là *không giảm*, hai số liền nhau được phép bằng nhau. Nếu số sau không bao giờ lớn hơn số trước thì đó là dãy **giảm**. Dãy chỉ theo một trong hai chiều ấy gọi là dãy **đơn điệu**. Dãy được phép đứng yên một lúc, nhưng không được quay đầu.

Chỉ tăng thôi thì chưa đủ. Nếu mỗi hồi chuông ông Kolumm cho vào nửa mét thì nước cũng chỉ đi một chiều, và đến tối là vào tới bếp nhà ông.

Thế còn nước cho vào theo sổ, liệu có tràn không? Tường cao hai mét. Đến giờ vạch nào cũng còn thấp hơn, nhưng Alice không định đứng đây đợi đến hồi chuông cuối. Cô đưa ra một lời hứa: *sau hồi chuông thứ $n$, tường còn trống ít nhất $\frac1n$ mét tính từ mép xuống.*

Sau hồi thứ nhất thì đúng, vì còn trống một mét. Sau hồi thứ hai phải còn ít nhất nửa mét, thực tế còn ba phần tư. Đến hồi thứ ba, ông Kolumm cho thêm một phần chín mét. Phần tường còn trống là

$$\frac34-\frac19=\frac{23}{36},\qquad\text{nhiều hơn}\qquad\frac13.$$

Alice không muốn hồi nào cũng phải tính như thế. Cô nhìn vào chính lời hứa. Trước hồi thứ ba phải chừa nửa mét, sau hồi thứ ba chỉ phải chừa một phần ba. Một nửa bớt đi một phần ba còn một phần sáu, vậy nước được dâng thêm tới một phần sáu mét, mà ông Kolumm chỉ cho vào một phần chín. Lời hứa vẫn giữ được.

![Hình 2. Phần được phép dùng và phần ông Kolumm cho vào. Thanh màu cam lần nào cũng ngắn hơn.](figs/02-vi.svg)

Hồi chuông nào cũng diễn ra như thế. Từ $\frac1{n-1}$ xuống $\frac1n$, lời hứa giảm đi

$$\frac1{n-1}-\frac1n=\frac{n-(n-1)}{(n-1)\,n}=\frac1{(n-1)\,n}.$$

Ông Kolumm chỉ cho vào $\frac1{n\cdot n}$, ít hơn số ấy, vì $n\cdot n$ lớn hơn $(n-1)\,n$. Lời hứa cũ đã đúng thì lời hứa mới cũng đúng, dù là hồi chuông thứ mấy. Trên tường lúc nào cũng còn một khoảng trống nhỏ, và nước không bao giờ lên tới mép. Ta nói dãy **bị chặn trên**, và $2$ là một **cận trên**: một số mà không vạch nào vượt qua.

## Đôi giày của Oliver

Nghe vậy, Oliver tin rằng nước sẽ dừng đúng ở mép tường. Muốn được chứng kiến tận nơi, cậu trèo xuống chiếc thang trong âu và ngồi trên một bậc, giày chỉ cách mặt nước một chút.

Ta gọi một độ cao là *khô* nếu không vạch nào vượt lên trên, dù là hồi chuông thứ bao nhiêu. Hai mét là khô, Alice vừa chứng minh xong. Oliver thì muốn chỗ thấp nhất mà giày vẫn khô. Cậu ngồi ở $1{,}5$ mét, đến hồi thứ 7 phải chạy lên. Cậu ngồi ở $1{,}6$ mét, đến hồi thứ 22 lại phải trút nước trong giày ra. Sau đó cậu ngồi hơi thấp hơn $1{,}7$ mét, và suốt cả buổi tối giày vẫn khô. Thế nhưng điều ấy không chứng minh được gì. Giày ướt một lần là đủ biết độ cao ấy không khô. Nhưng không đôi giày nào cho biết được một độ cao là khô, vì hồi chuông sau lúc nào cũng còn ở phía trước.

::: {.verse}
**Người ngồi thang**

| Ngồi thang đợi nước dâng lên,
| Ướt giày, lại nhảy bậc trên, lầm bầm.
| Chuông ngân, nước đến âm thầm,
| Lại lên bậc nữa, lại cầm giày hong.
| Ngồi hai mét ắt khô cong,
| Nhưng cao như thế, trong lòng chẳng ưa.
| Bậc nào thấp nhất cho vừa?
| Hẳn là có đấy, giày chưa biết mà.
:::

Có thật là có một độ cao khô thấp nhất không? Đó là câu hỏi về các con số chứ không phải về giày, và Chương 1 đã trả lời. Trục số không có kẽ hở: một tập hợp số không rỗng mà có cận trên thì có một cận trên nhỏ nhất, gọi là **cận trên đúng**, hay supremum. Các vạch phấn có cận trên là $2$. Vậy có một độ cao khô thấp nhất, ta gọi là $s$. Ta chưa biết $s$ cao bao nhiêu. Ta chỉ biết là có $s$.

![Hình 3. Những độ cao ướt và những độ cao khô. Ranh giới giữa hai bên là s, chỗ thấp nhất mà khô mãi mãi. Tranh chỉ vẽ từ 1,4 mét trở lên.](figs/03-vi.svg)

## Nước dừng ở s

Nói nước dừng ở $s$ nghĩa là gì? Mặt nước không lúc nào đứng hẳn. Hồi chuông nào ông Kolumm cũng cho thêm một ít, nên các vạch vẫn dâng, và không vạch nào nằm đúng ở $s$. Nhưng các vạch đến gần $s$ bao nhiêu cũng được, và đã gần thì không xa ra nữa. Đó là trò đánh cược của chương trước. Bạn nói phải gần bao nhiêu, nhỏ thế nào cũng được. Tôi nói một hồi chuông mà từ đó trở đi vạch nào cũng gần $s$ đến mức ấy. Nếu lần nào tôi cũng trả lời được thì $s$ là **giới hạn** của các vạch, và ta nói dãy hội tụ đến $s$.

"Một phần trăm mét," ông Kolumm ra đề.

Alice nhìn vào độ cao $s-0{,}01$. Chỗ này thấp hơn $s$, mà $s$ là độ cao khô *thấp nhất*. Vậy $s-0{,}01$ không khô, nghĩa là có một vạch vượt lên trên. Giả sử đó là vạch của hồi chuông thứ $N$. Từ đó trở đi các vạch không thể tụt xuống, nên mọi vạch sau cũng ở trên $s-0{,}01$. Cũng không vạch nào ở trên $s$, vì $s$ khô. Từ hồi thứ $N$, vạch nào cũng nằm trong một phần trăm mét ngay dưới $s$, và Alice thắng cược.

Một phần trăm hay số nào khác cũng thế thôi. Ta gọi độ rộng ấy là $\varepsilon$, đọc là epsilon, một chữ cái Hy Lạp. Số này nhỏ bao nhiêu cũng được, miễn là lớn hơn không. Ba bước vẫn y như vậy:

$$s-\varepsilon<a_N\le a_n\le s\qquad\text{với mọi }n\ge N.$$

![Hình 4. Một vạch lọt vào dải ngay dưới s. Sau đó không vạch nào ra khỏi dải được nữa.](figs/04-vi.svg)

Ở trò này, ai phải nói trước mới là chuyện đáng kể. Nếu Alice phải chọn hồi chuông trước thì ông Kolumm chỉ việc nhìn vạch của hồi ấy, thấy còn thấp hơn $s$ một chút, rồi đòi một khoảng còn nhỏ hơn thế. Lần nào cô cũng thua.

Đây là **định lý hội tụ đơn điệu**: một dãy tăng và bị chặn trên thì hội tụ, và giới hạn là cận trên đúng của dãy. Định lý đòi hai điều kiện, thiếu một điều cũng không được.

| Nước | Chỉ đi một chiều? | Luôn dưới một độ cao nào đó? | Kết cục |
|---|---|---|---|
| Âu thứ nhất, theo sổ | có | có, dưới 2 m | Dừng lại |
| Mỗi hồi chuông nửa mét | có | không | Vượt mọi độ cao bạn nêu ra |
| Lên 2 m, xuống 1 m, rồi lại lên | không | có | Không bao giờ dừng |

![Hình 5. Ba kiểu nước trong bảng. Chỉ kiểu đầu có đủ cả hai điều kiện.](figs/05-vi.svg)

Hãy xem lại hàng thứ hai. Dãy tăng mà không có cận trên thì với mỗi độ cao bạn nêu ra, có một vạch cao hơn, và mọi vạch sau cũng cao hơn. Vậy dãy tiến ra vô cực. Dãy đơn điệu chỉ có hai kết cục ấy.

Bây giờ ông Kolumm biết chắc nước ở âu thứ nhất sẽ dừng. Định lý không cho biết dừng ở độ cao nào, cũng không cho biết $N$ lớn bao nhiêu. Ông chấm mực và điền vào ô thứ mười chín: "Ở $s$."

## Nước chỉ hạ

Tất cả những điều trên lật ngược lại vẫn đúng. Dãy giảm mà luôn ở trên một số nào đó cũng hội tụ, và giới hạn là cận dưới lớn nhất, gọi là **cận dưới đúng**, hay infimum.

Ông Kolumm đang cần đến điều này. Ông muốn cắt một tấm vải vuông, diện tích đúng hai mét vuông, để đậy giếng, nhưng không ai biết cạnh phải dài bao nhiêu. Tấm vải dài $2$ mét, rộng $1$ mét thì đủ diện tích nhưng sai hình. Cạnh hình vuông nằm đâu đó giữa $2$ và $1$, vậy lấy số ở chính giữa là $1{,}5$. Muốn đủ diện tích, cạnh kia phải là $2:1{,}5$, khoảng $1{,}333$. Lại lấy số ở chính giữa, rồi cứ thế làm tiếp. Từ cạnh $x$ ta đi đến cạnh $\frac12\left(x+\frac2x\right)$.

| Bước | Một cạnh (m) | Cạnh kia (m) |
|---:|---:|---:|
| 1 | 2 | 1 |
| 2 | 3/2 = 1,5 | 1,333333 |
| 3 | 17/12 = 1,416667 | 1,411765 |
| 4 | 577/408 = 1,414216 | 1,414211 |

![Hình 6. Ba tấm vải cùng có diện tích hai mét vuông. Cạnh dài ngắn lại, cạnh ngắn dài ra, và tấm vải tiến dần đến hình vuông.](figs/06-vi.svg)

Vì sao cạnh dài chỉ có giảm? Lấy số ở chính giữa hai cạnh rồi dựng một hình vuông. Hình vuông ấy có diện tích lớn hơn tấm vải:

$$\Bigl(\frac{x+\frac2x}2\Bigr)^2-2=\Bigl(\frac{x-\frac2x}2\Bigr)^2>0.$$

Do đó cạnh mới vẫn còn dài quá. Cạnh kia thì ngắn quá, vì diện tích đúng bằng $2$. Số ở chính giữa một cạnh dài và một cạnh ngắn phải nhỏ hơn cạnh dài. Cho nên cạnh tiếp theo lại ngắn hơn. Các cạnh giảm dần mà không bao giờ xuống dưới $1$, và theo định lý, chúng có một giới hạn $L$.

Đã biết là có giới hạn thì ta tính ra được. Khi $x$ rất gần $L$ thì $\frac2x$ rất gần $\frac2L$, nên cạnh mới rất gần $\frac12\left(L+\frac2L\right)$. Nhưng các cạnh mới cũng tiến đến $L$. Một dãy không thể dừng ở hai chỗ khác nhau, nên

$$L=\frac12\Bigl(L+\frac2L\Bigr).$$

Từ đó $L=\frac2L$, tức là $L^2=2$. Cạnh tấm vải là $\sqrt2$.

Mọi cạnh trong bảng đều là phân số, thế mà không phân số nào có bình phương bằng $2$. Trên một bức tường chỉ biết phân số, các vạch này vẫn giảm, vẫn bị chặn, nhưng không có chỗ nào để dừng. Định lý đúng là nhờ trục số không có kẽ hở.

## Có dừng không đã, rồi hãy hỏi dừng ở đâu

Oliver rất thích mẹo dùng chữ $L$. Cậu đem thử với một âu mà vạch sau luôn cao gấp đôi vạch trước: $1,2,4,8$ rồi cao mãi. Đến cùng thì $L=2L$, vậy $L=0$. "Nước dừng ở đáy!" cậu gọi vọng lên từ chiếc thang, nước đã ngập đến cằm.

Cậu tính không sai. Nếu nước ở đó có giới hạn thì giới hạn phải là $0$. Nhưng phép tính ấy không cho biết có giới hạn hay không. Câu hỏi này phải hỏi trước, và muốn trả lời thì cần biết dãy có đơn điệu và bị chặn không.

## Con đường đã đi

![Hình 7. Từ những vạch phấn đến ô thứ mười chín.](figs/07-vi.svg)

::: {.verse}
**Ô thứ mười chín**

| Nước chỉ dâng, không hạ,
| Phía trên lại có trần,
| Hẳn có nơi dừng lại
| Cho nước cứ nhích gần.
|
| Bạn bảo: "Gần chừng ấy!"
| Tôi đáp: "Từ hồi này!"
| Về sau, vạch nào cũng
| Nằm gọn trong dải đây.
|
| Nước không trần thì vượt
| Mọi mái nhà, ngọn cây.
| Nước khi lên, khi xuống,
| Dừng chăng? Nào ai hay.
|
| Có chỗ dừng hay chẳng,
| Hỏi trước cho rõ ràng.
| Chỗ ấy cao mấy mét,
| Để sau, chớ vội vàng.
:::

Oliver vắt đôi tất ướt lên cửa âu thứ hai. Trên cửa có đóng đinh một bản hợp đồng cho vay nước, lãi một trăm phần trăm. Dòng cuối ghi: "Người giữ âu muốn chia ra nhận mấy kỳ cũng được." Nếu ông Kolumm đòi chia thành nhiều kỳ, thật nhiều kỳ, thì nước trong âu thứ hai sẽ vượt qua tất cả, hay cũng dừng lại, và dừng ở con số nào?

## Bí mật toán học

> **Đơn điệu.** Dãy $(a_n)$ là dãy tăng nếu $a_n\le a_{n+1}$ với mọi $n$, là dãy giảm nếu $a_n\ge a_{n+1}$ với mọi $n$, và là dãy đơn điệu nếu thuộc một trong hai loại ấy.
>
> **Định lý hội tụ đơn điệu.** Dãy tăng và bị chặn trên thì hội tụ, và $\lim a_n=\sup a_n$. Dãy giảm và bị chặn dưới thì hội tụ, và $\lim a_n=\inf a_n$. Vậy một dãy đơn điệu hội tụ khi và chỉ khi bị chặn.
>
> **Không có cận trên** thì dãy tăng tiến ra $\infty$.
>
> **Dãy cho bởi quy tắc** $a_{n+1}=f(a_n)$: trước hết chứng minh dãy bị chặn và đơn điệu, sau đó mới tìm $L$ từ $L=f(L)$, với $f$ liên tục tại $L$.

Ký hiệu $\sup$ đọc là "supremum", chỉ cận trên đúng, tức cận trên nhỏ nhất. Ký hiệu $\inf$ chỉ cận dưới đúng, tức cận dưới lớn nhất. Liên tục nghĩa là khi $a_n$ tiến đến $L$ thì $f(a_n)$ tiến đến $f(L)$. Quy tắc của tấm vải có tính chất này vì $L$ khác $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đơn điệu | Những vạch phấn không quay đầu | Chỉ cần xét chiều đi, khỏi phải xem hết mọi vạch |
| Bị chặn trên | Khoảng tường trống sau mỗi hồi chuông | Chặn đường ra vô cực |
| Cận trên đúng | Chỗ thấp nhất mà giày vẫn khô | Đặt tên cho một chỗ chưa ai nhìn thấy |
| Hội tụ | Dải mà không vạch nào ra khỏi được | Biết chắc là dừng dù chưa biết dừng ở đâu |
| $L=f(L)$ | Tấm vải thành hình vuông | Tìm ra chỗ dừng, khi đã biết là có |

## Thử nghĩ xem

1. Một dãy bắt đầu bằng $a_1=1$, số sau luôn là $\sqrt{2+a_n}$. Mấy số đầu là $1;\ 1{,}732;\ 1{,}932;\ 1{,}983$. Hãy chứng minh dãy luôn nhỏ hơn $2$ và tăng. Dãy tiến đến đâu?
2. Trong chứng minh, các vạch ở âu thứ nhất không được tụt xuống. Nếu được phép tụt thì chứng minh hỏng ở bước nào?
3. Một dãy tăng, mọi số của dãy đều nhỏ hơn $5$. Giới hạn có bắt buộc là $5$ không? Có thể là $5$ không?

::: {.answers}
**Lời giải.** 1. Nếu $a_n<2$ thì $2+a_n<4$, nên căn bậc hai lại nhỏ hơn $2$. Nếu $0<a<2$ thì $a^2<2a<2+a$, nên $a$ nhỏ hơn căn bậc hai của $2+a$, tức là dãy tăng. Vậy có giới hạn $L$, và từ $L=\sqrt{2+L}$ suy ra $L^2=2+L$, tức $L=2$ hoặc $L=-1$. Mọi số của dãy đều dương, vậy giới hạn là $2$. 2. Ở bước đi từ hồi thứ $N$ sang các hồi sau. Vẫn có một vạch vượt lên trên $s-\varepsilon$, nhưng vạch kế tiếp có thể lại thấp hơn. 3. Không bắt buộc: âu thứ nhất cũng luôn ở dưới $5$. Có thể: dãy $5-\frac1n$ tăng, luôn nhỏ hơn $5$ và tiến đến $5$.
:::

## Ghi chú lịch sử

**Cầu thang tám bậc.** Khi làm kênh đào Caledonian ở Scotland, Thomas Telford phải đưa tàu lên cao chín mươi foot, tức chừng 27 mét, trên một quãng ngắn. Ông xây tám âu lớn sát nhau trên sườn đồi và đặt tên là Neptune's Staircase, cầu thang của thần biển Neptune. Công việc ở đó kéo dài nhiều năm. Ở đầu kia của kênh, nền đất là bùn. Thợ phải đổ lên đó một khối đất đá khổng lồ, để cho lún suốt mười hai tháng rồi mới đào hố xây âu. Họ cũng phải đợi cho đến khi có thứ chịu nằm yên.

*Nguồn: Samuel Smiles, "The Life of Thomas Telford", Project Gutenberg, ebook 939.*

**Cạnh của 720.** Trong cuốn *Metrica*, Heron ở Alexandria mô tả đúng cách làm của tấm vải, với số $720$. Số chính phương kế trên là $729$, có cạnh $27$. Lấy $720$ chia cho $27$ được $26\frac23$, rồi lấy trung bình của hai số được $26\frac56$. Bình phương lên thì ra $720\frac1{36}$. Heron nói, ai muốn sai số nhỏ hơn nữa thì làm lại từ đầu, với $26\frac56$ thay cho $27$. Theo MacTutor, người Babylon đã biết cách này trước ông hai nghìn năm.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Heron of Alexandria", MacTutor.*
