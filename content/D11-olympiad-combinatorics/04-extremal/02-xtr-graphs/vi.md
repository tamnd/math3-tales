---
title: Lối đi giữa những dây chằng
form: 2
quote: "Áo nào đã ra khơi một lần thì về bờ phơi mãi chẳng khô. Áo còn đợi đi nữa."
by: "Bác thủy thủ, nói về chuyện phơi phóng"
---

Bác thủy thủ chưa bao giờ có được con tàu như ý, nên bác vẽ nó lên sàn nhà mà giữ. Bức vẽ bằng phấn trắng chiếm gần hết gian phòng. Không ai được giẫm lên tàu, vì vậy khách muốn đến bàn trà thì phải đi men theo tường.

Đó là một con tàu để giặt giũ. Tàu có mười cột buồm, hai mươi sợi dây, và sợi nào cũng để phơi áo. Hai cây cột cái là $A$ và $B$. Tám cây cột con đứng thành từng đôi: $C$ và $D$, $E$ và $F$, $G$ và $H$, $I$ và $J$. Mỗi đôi có một sợi dây nối hai cột với nhau, thế là bốn sợi. Rồi từ mỗi cột con, một sợi chạy sang $A$ và một sợi chạy sang $B$, thêm mười sáu sợi nữa.

![Hình 1. Con tàu mười cột, nhìn từ trên xuống. Các đoạn thẳng là hai mươi sợi dây.](figs/01-vi.svg)

Bác thủy thủ định bưng thau áo ướt đi dọc theo dây, từ cột này sang cột kia, và cuối cùng trở về đúng cây cột lúc xuất phát. Giữa đường bác không được qua cột nào hai lần, vì áo phơi ở đó còn đang nhỏ nước. Ta gọi một chuyến đi khép kín như thế là một **vòng**. Ba cột thì không đủ chỗ cho thau áo của bác, nên vòng phải có ít nhất bốn cột.

Mà không phải chỉ con tàu này. Mỗi mùa đông bác lại vẽ một con tàu mới, và bác muốn con tàu nào cũng có một vòng như thế. Khi vẽ, bác chỉ giữ ba điều luật. Mỗi sợi dây nối hai cột khác nhau. Giữa hai cột không bao giờ có hai sợi. Và ở mỗi cột có ít nhất ba sợi dây. Liệu bức vẽ nào theo đúng ba điều ấy cũng có một vòng đi qua ít nhất bốn cột?

Muốn thử trước khi đọc tiếp, bạn hãy chấm sáu chấm hoặc nhiều hơn lên giấy, rồi kẻ sao cho chấm nào cũng có ít nhất ba đoạn thẳng. Sau đó tìm một vòng. Tìm được rồi thì thử vẽ một hình không có vòng nào.

Các điểm, với những đoạn nối một số cặp điểm, gọi chung là một **đồ thị**. Cột là **đỉnh**, dây là **cạnh**, còn số sợi dây ở một cột là **bậc** của đỉnh ấy. Chữ "đỉnh" này không dính gì đến ngọn cột buồm.

## Oliver về nhà quá sớm

Oliver được phép đi trên bức vẽ, miễn là cởi giày. Cậu xuất phát từ $A$, sang $C$, rồi sang $D$. Một trong ba sợi dây ở $D$ dẫn về $A$, và cậu đi luôn sợi ấy. Cậu bảo: gặp dây dẫn về nhà mà bỏ qua thì biết bao giờ mới gặp lại. Được một vòng ba cột. Cậu thử từ những chỗ khác, lần nào cũng thế.

| Cậu đã đi | Sợi dây đưa cậu về | Số cột trong vòng |
|---|---|---:|
| $A$, $C$, $D$ | từ $D$ về $A$ | 3 |
| $E$, $F$, $B$ | từ $B$ về $E$ | 3 |
| $I$, $J$, $A$ | từ $A$ về $I$ | 3 |

![Hình 2. Ba chuyến đi của Oliver. Chuyến nào cũng chỉ có ba cột.](figs/02-vi.svg)

Vì vậy cậu tin rằng con tàu này không có vòng nào lớn hơn. Nhưng trong lúc ấy, Alice đã nhìn ra chuyến đi $A$, $C$, $B$, $E$ rồi về $A$. Vòng này có bốn cột, vậy là con tàu này ổn. Mùa đông tới sẽ có con tàu khác, và một vòng tình cờ trông thấy trên sàn hôm nay chẳng nói gì về con tàu ấy. Ta cần biết phải nhìn vào đâu, dù gặp con tàu nào, kể cả những con tàu chưa vẽ.

Lúc Oliver đứng ở $D$ vẫn còn một sợi dây sang $B$, mà $B$ thì cậu chưa ghé. Cậu đã quay về khi còn đi tiếp được. Vậy hãy để cậu đi tiếp chừng nào còn tới được một cột mới, và chỉ nghĩ đến đường về khi không còn cột nào như thế.

## Lối đi dài nhất

Theo dây đi từ cột này sang cột kia, không dùng cột nào hai lần, thì ta gọi đó là một **lối đi**. Sách vở gọi lối đi như thế là **đường đi đơn**, còn vòng thì gọi là **chu trình**. Ở bàn kẹo, Alice đã hỏi đứa nhiều kẹo nhất. Lần này cô hỏi lối đi dài nhất, nghĩa là lối đi qua nhiều cột nhất.

Có lối đi dài nhất không? Không cột nào được dùng hai lần, nên một lối đi có nhiều nhất mười cột. Vì thế chỉ có hữu hạn lối đi, mà trong hữu hạn con số thì bao giờ cũng có số lớn nhất. Ta không cần biết lối đi dài nhất là lối nào mà vẫn biết chắc là có.

Trên con tàu này, ta còn chỉ ra được một lối: $C$, $D$, $A$, $E$, $F$, $B$, $G$, $H$. Lối ấy có tám cột, và không thể có nhiều hơn. Muốn từ một đôi cột con sang đôi khác thì phải qua $A$ hoặc qua $B$, mà mỗi cột cái chỉ dùng được một lần. Vậy chỉ đổi đôi được nhiều nhất hai lần, và ghé được nhiều nhất ba đôi, tức là có nhiều nhất $3\cdot2+2=8$ cột.

Giờ hãy nhìn vào cột cuối cùng, cột $H$. Ở đó có ba sợi dây. Ba sợi ấy dẫn đi đâu?

![Hình 3. Lối đi dài nhất được kéo cho thẳng. Cả ba sợi dây ở cột cuối đều dẫn trở lại lối đi.](figs/03-vi.svg)

Chúng dẫn về $G$, về $B$ và về $A$, và cả ba cột này đều đã nằm trên lối đi. Đó không phải chuyện tình cờ. Thử hình dung một sợi dây ở cột cuối dẫn tới một cột nằm ngoài lối đi. Khi ấy ta đi tiếp theo sợi dây đó, và lối đi dài thêm một cột. Nhưng đâu có lối nào dài hơn lối này. Cho nên trên bất cứ con tàu nào, cột cuối của lối đi dài nhất cũng chỉ có những sợi dây dẫn ngược trở lại.

![Hình 4. Nếu cột cuối có dây sang một cột mới thì lối đi sẽ dài thêm. Lối đi dài nhất không có sợi dây như vậy.](figs/04-vi.svg)

## Đếm ngược

Phần còn lại là đếm, đếm từ cột cuối ngược về. Lùi một bước: có một cột. Lùi hai bước: cũng có một cột. Thế nhưng có tới ba sợi dây dẫn ngược, và chúng dẫn đến ba cột khác nhau, vì giữa hai cột không bao giờ có hai sợi. Hai sợi có thể kết thúc trong hai bước ấy. Sợi thứ ba thì phải lùi ít nhất ba bước.

![Hình 5. Lùi một hoặc hai bước thì chỉ có hai chỗ. Sợi dây thứ ba phải lùi xa hơn.](figs/05-vi.svg)

Hãy lấy sợi dây lùi xa nhất và bắt đầu từ cây cột ở đầu kia của sợi ấy. Từ đó cứ theo lối đi cho tới cột cuối. Quãng này có ít nhất ba bước, nghĩa là ít nhất bốn cột. Rồi sợi dây đưa ta về chỗ cũ, và vòng khép lại. Trên con tàu của bác thủy thủ, sợi lùi xa nhất đi năm bước, từ $H$ về $A$, và ta được vòng $A$, $E$, $F$, $B$, $G$, $H$ gồm sáu cột.

![Hình 6. Vòng mà cột cuối tìm ra. Hai cột C và D có trên lối đi nhưng không có trong vòng. Còn I và J thì lối đi không hề ghé.](figs/06-vi.svg)

Ta chỉ dùng ba điều luật, và dùng đến chuyện số cột hữu hạn. Vậy con tàu nào bác thủy thủ vẽ ra cũng có một vòng đi qua ít nhất bốn cột. Đổi số dây đi thì vẫn đếm y như thế.

| Mỗi cột có ít nhất | Sợi xa nhất lùi ít nhất | Vòng có ít nhất |
|---:|---:|---:|
| 2 sợi | 2 bước | 3 cột |
| 3 sợi | 3 bước | 4 cột |
| 4 sợi | 4 bước | 5 cột |
| $d$ sợi | $d$ bước | $d+1$ cột |

Khi mỗi cột có ít nhất ba sợi, liệu có hứa được năm cột không? Không, và chỉ cần một con tàu nhỏ để thấy điều đó. Vẽ bốn cột rồi nối mỗi cột với cả ba cột kia. Cột nào cũng có ba sợi dây, mà không vòng nào có quá bốn cột, vì cả tàu chỉ có bốn. Cũng như vậy, $d+1$ cột nối với nhau từng đôi một cho thấy hàng cuối của bảng không thể hứa nhiều hơn.

![Hình 7. Bốn cột, hai cột nào cũng có dây nối. Luật nào cũng được giữ, và không vòng nào có quá bốn cột.](figs/07-vi.svg)

## Đi vào chỗ bí mà được việc

Oliver đi lại trên bức vẽ một lần nữa. Cậu chẳng tìm lối đi dài nhất. Cậu chỉ sang cột mới chừng nào còn sang được: $A$, $C$, $B$, $D$. Tới đó cậu đứng co một chân và báo rằng mình bí rồi. Cả ba sợi dây ở $D$ đều dẫn về những cột cậu đã ghé. Bác thủy thủ bắt tay cậu.

Thế là đủ. Phép chứng minh chẳng có chỗ nào hỏi lối đi dài bao nhiêu. Ta chỉ cần lối đi không kéo dài được nữa ở cột cuối. Mà cứ sang cột mới mãi thì sớm muộn cũng đến lúc ấy, chậm nhất là khi đã dùng hết các cột. Thế là ta biết rằng có một vòng, và còn có hẳn một cách tìm: cứ sang cột mới cho tới khi bí, rồi theo sợi dây lùi xa nhất mà về. Từ $D$, đó là sợi dây về $A$, lùi ba bước, và vòng tìm được là $A$, $C$, $B$, $D$.

::: {.verse}
**Lời cây cột cuối**

| Theo dây đi mãi, đi hoài,
| Toàn sang cột mới, không hai lượt nào.
| Cột cùng, dây buộc trên cao:
| Ba dây đều dẫn trở vào lối quen.
| Dây đầu về cột kế bên,
| Dây hai lùi một bước thêm, hết rồi.
| Dây ba phải vượt xa xôi,
| Thành vòng bốn cột, đủ nơi phơi đồ.
:::

Sao Alice không hỏi luôn vòng dài nhất? Lúc đầu chưa ai biết là có vòng nào hay không. Còn lối đi thì lúc nào cũng có, vì chỉ một cây cột đứng một mình cũng đã là một lối đi.

## Tấm lưới dài ra mãi

Ta đã dùng đến chuyện số cột hữu hạn ở chỗ nào? Hãy hình dung một con tàu không có chỗ tận cùng. Từ một cột ở giữa, ba sợi dây chạy ra ba cột mới. Từ mỗi cột này lại có hai sợi chạy ra hai cột mới nữa, rồi từ mỗi cột ấy lại hai sợi, cứ thế không dứt. Sợi dây nào cũng dẫn ra xa thêm một bước, không sợi nào nối hai cột cách đều cột giữa. Cột nào cũng có ba sợi dây, đúng như luật. Đi ra một bước thì có $4$ cột, hai bước thì $10$, rồi $22$, rồi $46$.

![Hình 8. Tấm lưới chỉ mọc ra ngoài. Cột nào cũng có ba sợi dây, và chỉ một sợi trong số đó dẫn vào phía trong.](figs/08-vi.svg)

Con tàu này không có vòng nào. Giả sử có một vòng, hãy nhìn vào cột xa tâm nhất trên vòng ấy. Vòng vào cột này theo một sợi dây và đi ra theo một sợi khác. Không sợi nào trong hai sợi dẫn ra xa hơn, nên cả hai đều dẫn vào trong. Thế nhưng mỗi cột chỉ có một sợi dẫn vào trong, riêng cột ở giữa thì chẳng có sợi nào. Vậy ở đây kết luận sai, và phép chứng minh vấp ngay ở bước đầu: cứ đi ra ngoài mãi thì không bao giờ bí, và không có lối đi nào là dài nhất.

## Con đường đã đi

![Hình 9. Bốn bước để tìm ra vòng.](figs/09-vi.svg)

Loại câu đố này có một dấu hiệu: ta ghép dần được từng mảnh một, chẳng hạn thành một lối đi, mà số mảnh thì hữu hạn. Khi đó hãy lấy một cái không kéo dài thêm được nữa và nhìn vào mảnh cuối. Mảnh nào nối được với mảnh cuối cũng đã có mặt trong đó rồi, nếu không thì ta đã nối thêm được.

Oliver đi tìm đôi giày ở phía sau cột buồm và gặp một cái thùng. Trong thùng đầy những miếng mút ngâm nước lạnh, ngoài thùng dán một tờ giấy, mời năm người đứng rải rác trong phòng rồi cùng một lúc ném vào người đứng gần mình nhất. Cậu quay lại, chân vẫn đi tất, vì có một điều cậu muốn biết trước đã. Có chắc là sẽ có một người khô không?

## Bí mật toán học

> **Từ lối đi dài nhất đến một chu trình.** Cho một đồ thị hữu hạn, mỗi đỉnh có bậc ít nhất là $d$, với $d\ge2$. Khi đó có một chu trình gồm ít nhất $d+1$ đỉnh.
>
> **Vì sao.** Lấy một đường đi đơn dài nhất. Mọi đỉnh kề với đỉnh cuối đều nằm trên đường đi, vì nếu không thì còn đi tiếp được. Có ít nhất $d$ đỉnh kề như vậy, ở những chỗ khác nhau, nên có một đỉnh cách đỉnh cuối ít nhất $d$ bước. Từ đỉnh ấy theo đường đi đến đỉnh cuối, rồi về bằng một cạnh, ta được một chu trình có
>
> $$\text{ít nhất } d+1 \text{ đỉnh}.$$
>
> **Không thể hứa nhiều hơn.** Nếu $d+1$ đỉnh được nối với nhau từng đôi một thì đỉnh nào cũng có bậc $d$, và không chu trình nào có quá $d+1$ đỉnh.

Cách đọc các ký hiệu: $d$ là số dây ít nhất ở mỗi cột. Các đỉnh kề với một đỉnh là những đỉnh ở đầu kia của các cạnh từ nó. Chỉ cần đường đi không kéo dài được nữa ở đỉnh cuối, không nhất thiết phải dài nhất trong tất cả. Với $d=2$, chu trình có ít nhất $3$ đỉnh. Với $d=1$ thì có khi chẳng có chu trình nào, chẳng hạn hai cột với một sợi dây.

## Sổ tay của Alice

| Tôi muốn gì | Tôi đẩy cái gì tới tận cùng | Cẩn thận |
|---|---|---|
| Một vòng | Lối đi dài nhất, rồi nhìn vào cột cuối | Số cột phải hữu hạn |
| Một vòng mà tự tôi tìm được | Một lối đi đã bí | Chỉ sang cột mới, và về theo sợi dây lùi xa nhất |
| Thật nhiều dây nối đỏ với xanh (bài 4) | Cách sơn có nhiều dây như thế nhất | Sơn lại một cột thì không thể tốt hơn |
| Biết chắc rằng có vòng | Đừng lấy vòng dài nhất, vì có khi chẳng có vòng nào | Lối đi thì lúc nào cũng có, vòng thì chưa chắc |
| Chứng tỏ không hứa được năm cột | Bốn cột nối với nhau từng đôi một | Lời hứa phải đúng với mọi con tàu, nên muốn bác bỏ thì một con tàu là đủ |

## Thử nghĩ xem

1. Một bức vẽ có hữu hạn cột, có ít nhất một sợi dây, và không có vòng nào. Hãy chứng tỏ rằng có một cột mang đúng một sợi dây.
2. Trên một con tàu, cột nào cũng có ít nhất hai sợi dây. Bạn hứa được gì về các vòng của nó? Có vẽ được một con tàu như thế với sáu cột mà không vòng nào có quá ba cột không?
3. Trên một con tàu có ít nhất một sợi dây. Lấy một cột bất kỳ: trong những cột có dây nối với cột ấy, không có hai cột nào cùng số dây. Hãy chứng tỏ rằng có một cột mang đúng một sợi dây. Gợi ý: trước hết hãy hỏi cột nhiều dây nhất.
4. Mỗi cột của một con tàu được sơn đỏ hoặc xanh, và cách sơn này cho nhiều dây nối đỏ với xanh nhất có thể. Hãy chứng tỏ rằng ở cột nào cũng có ít nhất một nửa số dây dẫn sang màu kia.

::: {.answers}
**Lời giải.** 1. Lấy một lối đi dài nhất. Lối ấy có ít nhất hai cột, vì có một sợi dây. Mọi sợi dây ở cột cuối đều dẫn trở lại lối đi. Nếu có hai sợi thì sợi xa hơn sẽ khép thành một vòng. Vậy chỉ có một sợi. 2. Có một vòng đi qua ít nhất ba cột, như trong bảng. Với sáu cột, hãy vẽ hai vòng rời nhau, mỗi vòng ba cột. Cột nào cũng có hai sợi dây, và ngoài hai vòng ấy không còn vòng nào khác. 3. Gọi $A$ là cột nhiều dây nhất, chẳng hạn có năm sợi. Năm cột nối với nó, mỗi cột có ít nhất một sợi và nhiều nhất năm sợi, vì không cột nào hơn $A$. Chúng mang năm số khác nhau lấy từ $1$, $2$, $3$, $4$, $5$, nên số nào cũng phải có mặt, kể cả số $1$. Thay năm bằng một số khác thì lý do vẫn thế. 4. Chỉ có hữu hạn cách sơn, nên có một cách tốt nhất. Giả sử ở một cột nào đó có quá nửa số dây dẫn đến cột cùng màu. Sơn cột ấy sang màu kia. Khi đó ở cột ấy có nhiều dây nối đỏ với xanh hơn trước, còn những chỗ khác không đổi. Thế là được một cách sơn tốt hơn cách tốt nhất, vô lý.
:::

## Ghi chú lịch sử

**Một nửa số đỉnh.** Năm 1952, G. Dirac công bố bài báo "Some Theorems on Abstract Graphs" (Vài định lý về đồ thị trừu tượng) trong tập san của Hội Toán học London. Định lý mang tên ông nói về những đồ thị không có cạnh kép, với ít nhất ba đỉnh. Nếu mỗi đỉnh được nối với ít nhất một nửa số đỉnh của cả đồ thị thì có một chu trình đi qua tất cả các đỉnh. Với mười cột buồm, mỗi cột phải có ít nhất năm sợi dây. Cột con của bác thủy thủ chỉ có ba, và ở đó không thể có vòng nào đi qua cả mười cột, vì lối đi dài nhất cũng chỉ có tám. Ở đây cũng vậy, lời hứa dựa vào cây cột ít dây nhất.

*Nguồn: Eric W. Weisstein, MathWorld, "Dirac's Theorem", mở ngày 1 tháng 1 năm 2027.*
