---
title: Ba con dấu và tám ngăn hộp
form: 2
quote: "Ta đã được chứng nhận là mở. Dấu đóng rành rành trên tai trái."
by: "Mèo Euclid, vừa đi ngang hộp mực"
---

Bà Weyla có ba con dấu cao su và một chiếc hộp tám ngăn, và Oliver đem bữa tối của mình ra cược rằng đến tối sẽ không ngăn nào trống. Cược như thế là gan lắm, vì tối nay có bánh mận. Giáo sư Abel cược ngược lại, vì ông cũng thích bánh mận.

Ba con dấu khắc ba chữ L, M và Đ, dùng để đóng lên các ánh xạ. Một ánh xạ có thể được cả ba dấu, được vài dấu, hoặc chẳng được dấu nào. Mỗi con dấu trả lời có hoặc không, vậy có $2\cdot2\cdot2=8$ cách được đóng dấu, và chiếc hộp có mỗi cách một ngăn.

## Ba con dấu nói gì

Con dấu thứ nhất ta đã biết. **L** là *liên tục*: mỗi tập mở ở nơi đến có ảnh ngược mở.

Con dấu thứ hai trả lời câu hỏi mà cô bé Alice đã mang theo vào giấc ngủ. Dấu này nhìn theo hướng kia. Ta tô một tập mở ở *nơi đi*, rồi nhìn **ảnh** của tập ấy, tức là mọi điểm mà các điểm đã tô đi đến. Nếu ảnh của mỗi tập mở đều mở thì ánh xạ là một **ánh xạ mở** và được dấu **M**.

Con dấu thứ ba làm như thế với các tập đóng. Nếu ảnh của mỗi tập đóng đều đóng thì ánh xạ là một **ánh xạ đóng** và được dấu **Đ**. (Đóng nghĩa là phần còn lại mở, vẫn như trước.)

| Con dấu | Ta chọn | Ta nhìn | Phải là tập |
|---|---|---|---|
| L, liên tục | một tập mở $V$ ở nơi đến | ảnh ngược $f^{-1}(V)$ | mở |
| M, ánh xạ mở | một tập mở $U$ ở nơi đi | ảnh $f(U)$ | mở |
| Đ, ánh xạ đóng | một tập đóng $F$ ở nơi đi | ảnh $f(F)$ | đóng |

"Mở" và "đóng" đã là hai chữ vụng khi nói về tập, nay nói về ánh xạ cũng vụng nốt. Ánh xạ không mở thì chưa chắc đã đóng, và cũng có ánh xạ vừa mở vừa đóng.

## Búp bê đổi chỗ ngủ

Để bắt đầu, Alice đem ngôi nhà búp bê của truyện 2.1 ra. Nhà có bếp $a$, chiếu nghỉ $b$ và gác mái $c$, với các tập mở là $\varnothing$, $\{a\}$, $\{a,b\}$ và cả ngôi nhà. Các tập đóng là phần còn lại của từng tập ấy: cả ngôi nhà, $\{b,c\}$, $\{c\}$ và $\varnothing$. Mỗi phòng có một con búp bê, và một ánh xạ bảo mỗi con tối nay ngủ ở đâu. Ta viết ánh xạ thành một chuỗi ba chữ: $aab$ nghĩa là búp bê của $a$ và của $b$ ngủ trong bếp, còn búp bê của $c$ ngủ ở chiếu nghỉ.

Trước hết, cho tất cả ngủ chung một phòng. Đó là ba ánh xạ hằng, nên cả ba đều được dấu L. Nhưng hãy nhìn các ảnh. Nếu tất cả ngủ trong bếp thì chuỗi ấy là $aaa$. Tập rỗng có ảnh rỗng. Các tập $\{a\}$, $\{a,b\}$ và cả ngôi nhà đều có búp bê ở trong, mà con nào cũng vào bếp, nên cả ba lần ảnh đều là $\{a\}$. Tập này mở mà không đóng, và với các tập đóng ta cũng lại được $\{a\}$, vậy ánh xạ được L và M. Nếu tất cả ngủ trên gác mái thì mọi ảnh khác rỗng là $\{c\}$, đóng mà không mở: L và Đ. Còn nếu tất cả ngủ ở chiếu nghỉ thì ảnh là $\{b\}$, không mở cũng không đóng. Ánh xạ $bbb$ được một dấu L, thế là hết.

![Hình 1. Tất cả ngủ chung một phòng. Cả ba ánh xạ đều liên tục, còn hai con dấu kia thì tùy căn phòng.](figs/01-vi.svg)

Trà chưa nguội mà ba ngăn đã có chủ. Ngôi nhà có $27$ ánh xạ như vậy, vì mỗi con trong ba con búp bê được chọn một trong ba chỗ ngủ. Hai bạn thử hết. Ánh xạ đồng nhất $abc$, ai ngủ nhà nấy, được cả ba dấu. Ánh xạ $aba$, trong đó búp bê gác mái xuống bếp ngủ, chỉ được dấu M: ảnh của $\{a\}$, $\{a,b\}$ và cả ngôi nhà là $\{a\}$, $\{a,b\}$ và $\{a,b\}$. Nhưng lúc này những ai ngủ trong bếp? Búp bê của $a$ và của $c$, mà $\{a,c\}$ thì không mở. Ở ánh xạ $cbc$ thì ngược lại, búp bê bếp lên gác mái ngủ, và ánh xạ này chỉ được dấu Đ. Mười lăm ánh xạ không được dấu nào. Con mèo Euclid giẫm qua hộp mực, nên được một dấu M vào tai trái.

![Hình 2. Chiếc hộp. Mỗi ngăn vẽ một trong các ánh xạ thuộc ngăn ấy. Ngăn đầu hàng dưới còn trống.](figs/02-vi.svg)

Cả 27 ánh xạ đã đóng dấu xong, bảy ngăn đã có đồ, còn một ngăn thì chưa. Đó là ngăn dành cho những ánh xạ vừa mở vừa đóng mà *không* liên tục. Ngôi nhà không lấp nổi ngăn này. Ảnh của cả ngôi nhà phải vừa mở vừa đóng, mà trong danh sách chỉ có tập rỗng và chính ngôi nhà là như vậy. Thế thì phòng nào cũng có một con búp bê. Khi ấy tập mở $\{a\}$ đi đến một tập mở có một phòng, tập $\{a,b\}$ đi đến một tập mở có hai phòng, và rốt cuộc ai ngủ nhà nấy. Nhưng đó là $abc$, một ánh xạ liên tục. Giáo sư ân cần hỏi bánh hôm nay làm bằng loại mận nào.

## Vì sao ảnh khó bảo hơn

Sao M và Đ lại có thể rời nhau? Với dấu L, thử bằng tập mở hay bằng tập đóng cũng được, câu trả lời là một. Với ảnh thì không được như thế, và các con búp bê cho ta thấy lý do. Tập $\{a\}$ và phần còn lại $\{b,c\}$ không có phòng nào chung. Nhưng qua $aaa$, ảnh của tập này là $\{a\}$, ảnh của tập kia cũng là $\{a\}$. Những điểm khác nhau ở nơi đi có thể gặp nhau ở nơi đến, nên ảnh của phần còn lại không phải là phần còn lại của ảnh. Ảnh ngược thì không thể như vậy: mỗi con búp bê chỉ ngủ ở một chỗ, hoặc trong mảng sơn, hoặc ở phần còn lại.

Có một điều mà ảnh vẫn giữ. Gộp nhiều tập lại rồi mới cho đi, hay cho từng tập đi rồi gộp các ảnh lại, kết quả như nhau. Vậy với dấu M chỉ cần thử một cơ sở, tức là những tập mở nhỏ mà mọi tập mở khác đều do chúng gộp thành.

## Sợi dây chẳng bao giờ tới nơi

Alice vẽ lên tường hai đường thẳng cắt nhau và ghi số trên cả hai. Bà Weyla lấy một sợi dây thép, uốn sao cho tại mỗi vị trí $x$ dây có độ cao $y=\frac1x$. Nói cách khác, $x\cdot y=1$. Với các vị trí ở bên trái $0$, dây chạy phía dưới đường ngang theo đúng cách ấy. Bây giờ cho mọi điểm trên tường đi thẳng lên hoặc thẳng xuống đường ngang. Ánh xạ này gọi là một **phép chiếu**. Phép chiếu $p(x;y)=x$ bỏ độ cao đi, chỉ giữ lại vị trí. Ánh xạ này liên tục.

Phép chiếu có mở không? Một hình chữ nhật mở nho nhỏ trên tường đi đến một khoảng mở trên đường ngang, mà mọi tập mở trên tường đều do những hình chữ nhật như vậy gộp thành. Vậy phép chiếu được dấu M.

![Hình 3. Bên trái, một hình chữ nhật mở đi đến một khoảng mở. Bên phải, sợi dây là tập đóng mà đi đến cả đường thẳng thiếu số 0.](figs/03-vi.svg)

Còn đóng thì sao? Sợi dây là một tập đóng. Ai không đứng trên dây thì quanh mình cũng có một khoảng nhỏ không có dây. Ảnh của sợi dây gồm mọi vị trí mà phía trên hoặc phía dưới có dây.

| Vị trí $x$ | 1 | 1/2 | 1/10 | 1/100 | 0 |
|---|---:|---:|---:|---:|---|
| Độ cao của dây | 1 | 2 | 10 | 100 | không có dây |

Gần $0$ bao nhiêu tùy ý vẫn có dây. Đúng tại $0$ thì không. Ảnh là đường thẳng thiếu số $0$, và tập này không đóng, vì phần còn lại $\{0\}$ không mở. Ở nơi sắp tới $0$ thì sợi dây đã trốn lên cao, mà phép chiếu không nhìn thấy điều đó. Vậy phép chiếu được L và M, không được Đ.

::: {.verse}
**Lời sợi dây**

| Tôi đi tìm số không,
| Mỗi ngày gần thêm chút.
| Càng gần càng leo vút,
| Lên mãi giữa mênh mông.
|
| Bóng tôi nằm sát đất,
| Trải dọc suốt đường ngang,
| Hở một chấm giữa hàng:
| Chỗ tôi leo cao nhất.
:::

## Gập đôi đường thẳng

Ánh xạ $f(x)=x^2$ gập đôi đường thẳng tại $0$. Ánh xạ này liên tục. Khoảng mở từ $-1$ đến $1$ đi đến mọi số từ $0$ đến $1$, *có* $0$ và không có $1$. Sát dưới $0$ ảnh không có điểm nào, vì không có bình phương nào là số âm, nên ảnh không mở. Không được dấu M.

![Hình 4. Khoảng từ −1 đến 1 không có đầu mút. Ảnh của khoảng ấy lại có một đầu mút là 0, chỗ đường thẳng bị gập.](figs/04-vi.svg)

Nhưng ánh xạ này đóng, và hôm qua ta không mất công vô ích. Trên nửa bên phải, kể từ $0$, phép bình phương là một phép đồng phôi từ nửa ấy đến chính nửa ấy, với đường về là căn bậc hai. Phép đồng phôi đưa tập đóng đến tập đóng. Tập đã đóng trong nửa đường thẳng thì cũng đóng trong cả đường thẳng, vì phần còn lại chỉ có thêm các vị trí ở bên trái $0$ và vẫn mở. Nửa bên trái cũng vậy. Thế thì cứ cắt một tập đóng tại $0$, cho cả hai phần đi, rồi gộp hai ảnh lại: hai tập đóng, gộp lại vẫn đóng. Ánh xạ này được L và Đ.

Alice tìm được một ánh xạ còn đơn giản hơn mà cũng được đúng hai dấu ấy. Cô lấy đoạn $[0;1]$ của đường thẳng, có cả hai đầu mút, rồi cho mỗi điểm của đoạn đi đến chính điểm ấy trên đường thẳng. Ở truyện 2.2, một tập là mở trong một phần nếu có một tập mở của toàn thể cắt phần ấy đúng ở đó. Vậy coi riêng đoạn ấy là một không gian thì cả đoạn mở, còn trong đường thẳng thì không. Nếu lấy $(0;1)$, thiếu cả hai đầu mút, thì được L và M, không được Đ.

## Ngăn thứ tám

Đã bảy giờ kém mười lăm. Bánh mận đã dọn lên bàn. Oliver buồn bã nhìn dải đồng mà hôm qua bà Weyla uốn thành đường tròn, giờ lại nằm thẳng đuột. Rồi cậu nhìn lại lần nữa.

Ánh xạ $w$ đã uốn dải $[0;1)$ thành đường tròn, và đó là một song ánh: mỗi điểm có đúng một bạn. Ứng viên của Oliver là đường về $w^{-1}$, ánh xạ duỗi thẳng đường tròn ra. Ta đã biết ánh xạ này *không* liên tục, vì bị rách ở mối nối. Vậy một tập mở của đường tròn được đưa đến đâu? Cậu lấy một cung quanh mối nối, từ $\frac78$ qua mối nối đến $\frac18$, không kể hai đầu, rồi duỗi ra. Một mảnh nằm ở cuối dải, giữa $\frac78$ và $1$. Mảnh kia nằm ở đầu dải, từ $0$ đến $\frac18$, có cả $0$. Cả hai đều mở trong dải đồng. Đây không phải chuyện tình cờ. Cung ấy đi đến đúng những điểm của dải mà $w$ uốn vào cung. Vậy ảnh của cung qua $w^{-1}$ chính là ảnh ngược của cung qua $w$. Mà $w$ liên tục, nên ảnh ngược của mỗi tập mở là mở, của mỗi tập đóng là đóng.

![Hình 5. Một cung mở quanh mối nối rời thành hai mảnh, và cả hai đều mở trong dải đồng. Mảnh đầu có số 0, và trước 0 thì không có dải.](figs/05-vi.svg)

Mở, đóng, và không liên tục: ngăn thứ tám đã có chủ, và Oliver ăn hai miếng bánh. Đây là lần đầu tiên trong đời cậu thắng cược, nên gặp ai cậu cũng giảng lý do: với một song ánh thì bao giờ cũng có hai cách nhìn một sự việc. Ảnh qua lượt đi chính là ảnh ngược qua lượt về. Vì vậy, nếu $f$ là một song ánh liên tục thì đòi dấu M, đòi dấu Đ hay đòi lượt về liên tục cũng là một. Hóa ra câu hỏi của Alice là một câu hỏi hay: ở phép đồng phôi, các tập mở phải khớp theo cả hai hướng. Phép thử là một song ánh có hai con dấu, L và M. Chớ quên hai chữ song ánh: phép chiếu cũng có đủ hai dấu ấy mà không phải là phép đồng phôi.

| Ánh xạ | L | M | Đ |
|---|:-:|:-:|:-:|
| mọi phép đồng phôi | có | có | có |
| phép chiếu bức tường xuống một đường thẳng | có | có | không |
| phép bình phương, trên cả đường thẳng | có | không | có |
| uốn dải đồng thành đường tròn, $w$ | có | không | không |
| duỗi thẳng đường tròn, $w^{-1}$ | không | có | có |

## Con đường đã đi

![Hình 6. Ba câu hỏi, và các câu trả lời dùng vào việc gì.](figs/06-vi.svg)

::: {.verse}
**Chiếc hộp**

| Dấu đầu hỏi khách từ đâu,
|     Hai con dấu nữa hỏi câu: về đâu?
| Biết hai dấu, chớ gật đầu:
|     Dấu ba có được không, đâu dễ lường.
|
| Chỉ khi mỗi khách một giường,
|     Giường nào cũng khách, chẳng nhường cho ai:
| Dấu M đã đóng, chẳng sai,
|     Dấu Đ lập tức sánh vai kề bên.
:::

Mọi người còn đang ngồi ăn thì một lá thư được đẩy qua khe cửa. Thư ẩm và có mùi biển. Người viết đọc báo thấy nói ở nhà này, ai đưa ánh xạ nào đến cũng được thử giúp, nên có lời nhờ. Trên đảo của ông, ông viết, ánh xạ thì chẳng thiếu. Nhưng muốn đóng dấu phải có tập mở, mà thứ ấy ông không có. Có ánh xạ rồi mà chưa ai viết ra bản danh sách, thì phải làm sao?

## Bí mật toán học

> Cho $f:X\to Y$ là một ánh xạ giữa hai không gian tô pô.
>
> **Ánh xạ mở:** với mỗi tập mở $U$ trong $X$, ảnh $f(U)$ mở trong $Y$. Chỉ cần thử các tập $U$ của một cơ sở.
>
> **Ánh xạ đóng:** với mỗi tập đóng $F$ trong $X$, ảnh $f(F)$ đóng trong $Y$.
>
> **Tính độc lập:** trong ba tính chất liên tục, mở và đóng, không tính chất nào suy ra được từ hai tính chất kia, và cả tám cách kết hợp đều có thật.
>
> **Với song ánh:** nếu $f$ là một song ánh liên tục thì ba câu sau nói cùng một điều: $f$ là phép đồng phôi, $f$ mở, $f$ đóng. Lý do chỉ dài một dòng, với $g=f^{-1}$ là đường về:
>
> $$g^{-1}(U)=f(U).$$

Cách đọc các ký hiệu: $f(U)$ là tập mọi điểm $f(x)$ với $x$ thuộc $U$. Ảnh giữ phép gộp, $f(U_1\cup U_2)=f(U_1)\cup f(U_2)$, nhưng với phần chung thì ta chỉ biết $f(U_1\cap U_2)$ nằm trong $f(U_1)\cap f(U_2)$. Tập mọi điểm $(x;y)$ của bức tường gọi là $\mathbb R^2$, và các hình chữ nhật mở là một cơ sở. Phép chiếu là ánh xạ $p:\mathbb R^2\to\mathbb R$ với $p(x;y)=x$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ánh xạ mở | Tô ở nơi đi, nhìn ở nơi đến | Mang khoảng trống quanh mỗi điểm sang bên kia |
| Ánh xạ đóng | Cũng vậy, với các tập đóng | Xem có đánh rơi mép nào không |
| Ảnh khó bảo hơn | Cả ba con búp bê ngủ trong bếp | Hiểu vì sao M và Đ là hai con dấu |
| Mở mà không đóng | Sợi dây không bao giờ tới 0 | Cẩn thận với phép chiếu |
| Đóng mà không mở | Đường thẳng gập đôi tại 0 | Cẩn thận với chỗ gập |
| Song ánh liên tục có M hoặc Đ | Bữa tối của Oliver | Nhận ra phép đồng phôi mà khỏi xét đường về |

## Thử nghĩ xem

1. Trong nhà búp bê, ánh xạ $bbc$ được những dấu nào? Ở đó búp bê bếp ra chiếu nghỉ ngủ, hai con kia ở yên.
2. Xét lại $f(x)=x^2$, nhưng lần này nơi đến chỉ là nửa đường thẳng gồm mọi số từ $0$ trở lên. Bây giờ $f$ có phải là ánh xạ mở không?
3. Nối hai ánh xạ mở thành hàng, trước $f$, sau $g$. Ánh xạ $g\circ f$ có mở không? Còn nếu $f$ được dấu L và $g$ được dấu M thì sao?

::: {.answers}
**Lời giải.** 1. L và Đ. Ảnh ngược của các tập mở là $\varnothing$, với $\{a\}$ lại là $\varnothing$, rồi $\{a,b\}$ và cả ngôi nhà, tất cả đều mở. Ảnh của các tập đóng $\{c\}$, $\{b,c\}$ và cả ngôi nhà là $\{c\}$, $\{b,c\}$ và $\{b,c\}$, tất cả đều đóng. Nhưng ảnh của $\{a\}$ là $\{b\}$, và tập này không mở. 2. Có. Khoảng từ $-1$ đến $1$ vẫn đi đến các số từ $0$ đến $1$, có $0$ và không có $1$, nhưng trong nửa đường thẳng thì tập này mở, vì ở đó dưới $0$ chẳng thiếu gì. Con dấu thuộc về ánh xạ cùng với cả hai bản danh sách. 3. Có: $f(U)$ mở, nên $g(f(U))$ mở. Trong trường hợp sau, dấu nào cũng có thể mất. Lấy $f$ là ánh xạ $bbb$ và $g$ là ánh xạ đồng nhất: nối lại được $bbb$, có L mà không có M. Lấy $f$ là ánh xạ đồng nhất và $g$ là ánh xạ $aba$: nối lại được $aba$, có M mà không có L.
:::

## Ghi chú lịch sử

**"Xin lưu ý."** Trong cuốn sách năm 1914, Felix Hausdorff giải thích ánh xạ liên tục bằng tập mở và bằng tập đóng. Ngay sau đó ông dặn người đọc: điều kiện này *không* nói rằng một tập đóng ở nơi đi phải có ảnh đóng ở nơi đến, mà nói ngược lại. Nói bằng lời của truyện này: con dấu L không phải là con dấu Đ. Trước hết hãy hỏi mình đang nhìn theo hướng nào.

*Nguồn: F. Hausdorff, Grundzüge der Mengenlehre, Veit, Leipzig 1914, tr. 361.*
