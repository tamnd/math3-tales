---
title: Lời hứa của chỗ dốc nhất
form: 2
quote: "Tôi chưa đo độ cao chỗ ấy bao giờ, nhưng tôi biết chắc chỗ ấy không thể cao quá bao nhiêu."
by: "Bác giữ cáp, khi có người hỏi về tấm biển"
---

Sau căn nhà gỗ có một tấm biển đóng trên cọc, và Oliver mang theo cả một gói muối để đến bắt bẻ tấm biển ấy.

Trên biển là nét chữ của bác giữ cáp: "Đi thẳng về phía đông một kilômét. Không chỗ nào dốc quá 300 mét trên một kilômét. Vậy đến cuối đường, bạn đứng cao hơn đây nhiều nhất 300 mét. Sai thì tôi ăn cái mũ của tôi." Muối là để chấm mũ. Bác giữ cáp thú thật rằng bác chưa từng đo độ cao trên đường này. Bác chỉ đi qua một lần, đến đâu đọc độ dốc đến đấy.

Người chỉ nhìn độ dốc thì làm sao dám hứa về độ cao?

![Hình 1. Tấm biển sau căn nhà gỗ. Oliver mang muối, còn Alice mang bản đồ.](figs/01-vi.svg)

## Sợi dây căng từ đầu đến cuối đường

Cô bé Alice có mang theo tấm bản đồ của căn nhà gỗ, mà bản đồ thì biết các độ cao. Cách nhà gỗ $x$ kilômét về phía đông, ta đứng ở độ cao $1200+100(3x-x^3)$ mét, và tại đó mặt đất dốc lên về phía đông $300(1-x^2)$ mét trên một kilômét.

| Số kilômét về phía đông | Độ cao, mét | Độ dốc tại đó, mét trên một kilômét |
|---:|---:|---:|
| 0 | 1200 | 300 |
| 0,25 | 1273,4 | 281,25 |
| 0,5 | 1337,5 | 225 |
| 0,75 | 1382,8 | 131,25 |
| 1 | 1400 | 0 |

Đến cuối đường, Oliver đứng cao hơn lúc đầu 200 mét, thế là cái mũ thoát nạn. Lên 200 mét trên một kilômét, tức là độ dốc trung bình bằng 200. Oliver muốn ít ra cũng tìm được chỗ mà mặt đất dốc đúng bằng mức trung bình ấy. Cậu tìm ngay chính giữa đường, nhưng ở đó độ dốc là 225. Chỗ cần tìm nằm xa hơn một chút. Từ $300(1-x^2)=200$ suy ra $x^2=\frac13$, vậy $x$ khoảng $0{,}577$.

Có phải lúc nào cũng có một chỗ như thế? Alice vẽ con đường nhìn từ bên cạnh, rồi vẽ thêm một sợi dây căng thẳng từ đầu đường đến cuối đường. Sợi dây lên đều, mỗi kilômét 200 mét. Ở hai đầu, mặt đất và sợi dây gặp nhau. Ở khoảng giữa, mặt đất nằm cao hơn, và có một chỗ khoảng hở lớn nhất. Tại đó khoảng hở không lớn thêm nữa mà cũng chưa nhỏ lại. Vậy tại chỗ ấy mặt đất dốc đúng bằng sợi dây.

![Hình 2. Con đường nhìn từ bên cạnh, chiều cao được kéo giãn. Khoảng hở giữa mặt đất và sợi dây lớn nhất ở 0,577 km, khoảng 38,5 mét, và tại đó mặt đất chạy song song với sợi dây.](figs/02-vi.svg)

Cách này dùng được cho mọi con đường thẳng, miễn là tại mỗi chỗ trên đường, độ cao đều có độ dốc. Nếu mặt đất nằm dưới sợi dây thì lấy chỗ hở sâu nhất, còn nếu mặt đất trùng với sợi dây suốt dọc đường thì lấy chỗ nào cũng được. Đó là **định lý giá trị trung bình** ở N1, Chương 8, còn gọi là định lý Lagrange: ở đâu đó trên đường, độ dốc đúng bằng độ dốc trung bình. Trên núi có rất nhiều hướng, nhưng đã đi trên một đường thẳng thì chỉ còn một con số đáng kể, là quãng đường đã đi. Theo 5.1, ở đâu độ cao khả vi thì ở đó có độ dốc dọc theo đường đi, chính là tích vô hướng của gradient với hướng đi.

Giờ thì ta hiểu vì sao tấm biển dám nói chắc như vậy. Giả sử sau một kilômét có người đứng cao hơn trước quá 300 mét. Khi ấy độ dốc trung bình của quãng đường lớn hơn 300, và ở đâu đó trên đường phải dốc đúng chừng ấy. Nhưng bác giữ cáp không gặp chỗ nào như vậy. Nói chung: **trên một đường thẳng, độ cao thay đổi nhiều nhất bằng độ dốc lớn nhất dọc đường nhân với độ dài của đường.** Người ta gọi đó là **bất đẳng thức giá trị trung bình**.

Oliver đi thử thêm ba đường thẳng nữa. Độ dốc vẫn là độ dốc dọc theo đường đi, tính bằng mét trên một kilômét.

| Đường thẳng trên bản đồ | Độ dài | Độ dốc lớn nhất | Nhiều nhất | Thật sự |
|---|---:|---:|---:|---:|
| nhà gỗ đến $(1;\ 0)$ | 1 km | 300 | 300 m | 200 m |
| $(1;\ 0)$ đến đỉnh $(1;\ 1)$ | 1 km | 300 | 300 m | 200 m |
| nhà gỗ đến đỉnh $(1;\ 1)$ | 1,41 km | 424 | 600 m | 400 m |
| nhà gỗ đến đèo $(1;\ -1)$ | 1,41 km | 0 | 0 m | 0 m |

Ở hàng thứ ba là các số đã làm tròn, số đúng là $\sqrt2$ km và $300\sqrt2$, tích của chúng bằng 600. Không hàng nào có con số thật vượt quá lời hứa.

![Hình 3. Bốn đường thẳng trên bản đồ của căn nhà gỗ. Đường đến đèo chạy dọc theo đường mức 1200 mét.](figs/03-vi.svg)

::: {.verse}
**Lời tấm biển**

| Một cây số, chẳng mấy xa,
| Cao thêm nhiều nhất chỉ là ba trăm.
| Độ cao tôi chẳng hỏi thăm,
| Chỉ xem chỗ dốc nhất nằm nơi đâu.
| Cứ đi thẳng hướng từ đầu,
| Đường không đứt quãng, trước sau giữ lời.
:::

## Bánh xe không lúc nào đứng yên

Sau ga trên có một bánh xe cũ, ngày trước dùng để đỡ dây cáp. Bánh xe nằm ngang như mặt bàn, bán kính 2 mét, và một động cơ nhỏ vẫn quay bánh xe mỗi phút một vòng. Oliver ngồi lên vành. Sau một vòng, cậu lại ở đúng chỗ cũ, tức là vị trí thay đổi 0 mét, nên vận tốc trung bình cũng bằng 0. Cậu nghĩ, theo định lý thì phải có lúc vận tốc của cậu đúng bằng vận tốc trung bình, tức là có lúc cậu đứng yên. Cậu sẽ bước xuống đúng lúc ấy. Thế là Oliver giơ sẵn một chân và quay đủ bốn vòng.

Lúc ấy không đến. Mỗi phút vành bánh xe đi được $2\pi\cdot2$, khoảng $12{,}57$ mét, không lúc nào chậm hơn hay nhanh hơn. Sai ở đâu? Vị trí của Oliver gồm hai con số, cậu ở cách tâm bao xa về phía đông và bao xa về phía bắc, và mỗi con số có tốc độ riêng:

| Oliver ngồi ở | Tốc độ về phía đông | Tốc độ về phía bắc | Tốc độ trên vành |
|---|---:|---:|---:|
| phía đông | 0 | 12,57 | 12,57 |
| phía bắc | $-12{,}57$ | 0 | 12,57 |
| phía tây | 0 | $-12{,}57$ | 12,57 |
| phía nam | $12{,}57$ | 0 | 12,57 |

Con số "đông" có những lúc tốc độ bằng 0, con số "bắc" cũng vậy. Xét riêng từng con số thì định lý đều đúng. Nhưng đó là những lúc khác nhau. **Với nhiều giá trị cùng thay đổi, không nhất thiết có một chỗ mà tất cả đều đạt đúng mức trung bình.**

![Hình 4. Bánh xe nhìn từ trên, với vận tốc ở tám vị trí. Ở phía đông và phía tây (màu xanh), Oliver chỉ đi về phía bắc hoặc phía nam, nên tốc độ về phía đông bằng 0. Ở phía bắc và phía nam (màu cam), tốc độ về phía bắc bằng 0. Các mũi tên dài bằng nhau.](figs/04-vi.svg)

Bất đẳng thức thì vẫn đúng. Hãy xem một phần tư vòng, từ phía đông đến phía bắc:

| Một phần tư vòng | Trên vành | Theo đoạn thẳng |
|---|---:|---:|
| Quãng đường | $12{,}57:4$, khoảng $3{,}14$ m | $\sqrt{2^2+2^2}$, khoảng $2{,}83$ m |
| Thời gian | $\frac14$ phút | $\frac14$ phút |
| Tốc độ trung bình | $12{,}57$ m một phút | khoảng $11{,}3$ m một phút |

Đoạn thẳng ngắn hơn $12{,}57\cdot\frac14$. Vì sao phải như thế? Ta chỉ nhìn theo một hướng, hướng của đoạn thẳng, và hỏi Oliver đã đi được bao xa theo hướng ấy. Đó chỉ là một con số, giống như vị trí của một cái bóng trên đoạn thẳng. Con số ấy bắt đầu từ 0 và kết thúc ở $2{,}83$.

Với một con số thì định lý đúng. Vậy có lúc tốc độ của cái bóng đúng bằng mức trung bình, $11{,}3$ mét một phút. Nhưng tốc độ của cái bóng mới là phần vận tốc của Oliver theo một hướng, mà một phần thì không thể dài hơn cả mũi tên. Vì vậy $11{,}3$ không thể vượt quá $12{,}57$.

Cũng theo cách ấy, đoạn thẳng không bao giờ dài hơn tốc độ lớn nhất nhân với thời gian. Điều này đúng với mọi chuyển động, trong mặt phẳng cũng như trong không gian.

![Hình 5. Một phần tư vòng. Cái bóng của Oliver trên đoạn thẳng đi từ 0 đến 2,83 mét. Không lúc nào cái bóng nhanh hơn Oliver.](figs/05-vi.svg)

Bác giữ cáp kéo phanh cho bánh xe dừng lại. Bây giờ Oliver mới bước xuống được.

## Một mét trên bản đồ

Bác giữ cáp cất củi trên nóc một ngọn tháp tròn. Có con dốc dẫn lên, vòng quanh tháp đúng một lượt, nằm trong khoảng cách tâm từ 10 đến 20 mét. Ở phía đông, một bức tường chắn ngang con dốc, từ mép trong ra mép ngoài. Bên này tường là chân dốc, bên kia tường là đỉnh dốc, cao hơn $9{,}42$ mét. Con dốc lên đều theo vòng quay. Ở giữa con dốc, cách tâm 15 mét, một vòng dài $2\pi\cdot15$, khoảng $94{,}2$ mét, nên độ dốc ở đó là $9{,}42:94{,}2=0{,}1$ mét trên một mét. Ở mép trong, một vòng chỉ dài $62{,}8$ mét, nên độ dốc là $0{,}15$. Không chỗ nào dốc hơn thế.

Alice và Oliver đứng ở giữa con dốc, cách tâm 15 mét. Alice ở chân dốc, cách tường nửa mét về phía bắc, còn Oliver ở đỉnh dốc, cách tường nửa mét về phía nam. Trên bản đồ, hai bạn cách nhau 1 mét. Vậy Oliver chỉ đứng cao hơn nhiều nhất $0{,}15$ mét, và với tay là bắt được tay Alice?

Không với tới được. Ở giữa con dốc, cứ nửa mét đường thì lên 5 xentimét. Vậy Alice đứng cao hơn chân dốc $0{,}05$ mét, còn Oliver đứng thấp hơn đỉnh dốc $0{,}05$ mét. Giày của Oliver ở cao hơn giày của Alice $9{,}42-0{,}05-0{,}05=9{,}32$ mét.

![Hình 6. Con dốc quanh tháp, và cũng con dốc ấy trên bản đồ. Đường thẳng từ A đến O dài 1 mét, nhưng xuyên qua tường. Nếu đi trên con dốc thì phải đi khoảng 93 mét.](figs/06-vi.svg)

Đường thẳng trên bản đồ xuyên qua bức tường, mà ở đó không có mặt dốc nào, nên cũng chẳng có độ dốc nào để đọc. Vậy lời hứa có một điều kiện. **Toàn bộ đoạn đường thẳng phải nằm trong miền mà ta biết độ dốc.** Nếu đi vòng theo con dốc thì mọi thứ lại ổn. Alice phải đi khoảng 93 mét, và $0{,}15\cdot93$ bằng khoảng 14, lớn hơn $9{,}32$. Trên một con đường cong, độ cao cũng chỉ phụ thuộc một con số là số mét đã đi, nên lời hứa vẫn đúng với độ dài của con đường cong ấy.

## Nơi chẳng chỗ nào dốc

Dưới chân tháp có một bãi cỏ cong như móng ngựa, chỗ nào và hướng nào độ dốc cũng bằng 0. Cả bãi có cao bằng nhau không? Với hai điểm nối được bằng một đường thẳng nằm trong bãi cỏ, lời hứa nói: chênh nhau nhiều nhất là $0$ nhân với độ dài, tức là 0. Nhưng đường thẳng nối hai đầu móng ngựa thì chạy ra ngoài bãi cỏ.

Thế thì ta đi vòng. Không kể phần mép, quanh mỗi điểm của bãi cỏ đều có một hình tròn nhỏ nằm trọn trong bãi. Trong hình tròn, đường thẳng nào cũng nằm gọn bên trong, nên cả hình tròn cao bằng nhau. Bây giờ ta đi vòng từ đầu này sang đầu kia, và xét đoạn dài nhất tính từ chỗ xuất phát mà độ cao vẫn như lúc đầu. Giả sử đoạn ấy hết trước khi hết đường. Quanh điểm cuối của đoạn cũng có một hình tròn bằng phẳng, chứa thêm một chút đường phía sau. Vậy độ cao còn giữ nguyên thêm một chút nữa, và đoạn ấy chưa phải dài nhất. Do đó đoạn ấy phải kéo đến tận đầu kia.

![Hình 7. Bên trái là bãi cỏ cong, với những hình tròn bằng phẳng nối từ đầu này đến đầu kia. Đường thẳng (nét đứt) chạy ra ngoài bãi. Bên phải là hai bãi cỏ bị một khối đá ngăn đôi. Trên mỗi bãi, độ dốc đâu cũng bằng 0, nhưng hai bãi không cao bằng nhau.](figs/07-vi.svg)

**Nếu độ dốc bằng 0 ở mọi nơi trong một miền, và trong miền ấy từ một điểm bất kỳ đi tới được mọi điểm khác, thì cả miền có cùng một độ cao.** Không đi được đến nhau thì câu ấy sai. Hai bãi cỏ bị một khối đá ngăn đôi có thể đều phẳng lì, một bãi ở độ cao 1300 mét, bãi kia 1350 mét.

## Con đường đã đi

![Hình 8. Độ dốc lớn nhất hứa được điều gì, và lời hứa dừng lại ở đâu.](figs/08-vi.svg)

Bác giữ cáp lấy bút chì viết thêm vào tấm biển: "đường phải thẳng, và không đứt quãng". Muối thì Oliver đem chấm quả trứng luộc của bữa trưa. Cậu đã biết rằng độ dốc dọc cả con đường cho ta hay độ cao thay đổi nhiều nhất bao nhiêu. Nhưng nếu ngọn núi tuân theo một quy luật đơn giản, liệu độ dốc tại một điểm duy nhất có cho biết độ cao của chính điểm ấy không?

## Bí mật toán học

> **Định lý giá trị trung bình.** Cho $f$ là hàm khả vi nhận giá trị trong $\mathbb R$ trên một miền mở chứa toàn bộ đoạn thẳng từ $\mathbf a$ đến $\mathbf b$. Khi đó trên đoạn ấy có một điểm $\mathbf c$ sao cho
> $$f(\mathbf b)-f(\mathbf a)=\nabla f(\mathbf c)\cdot(\mathbf b-\mathbf a).$$
>
> **Bất đẳng thức giá trị trung bình.** Cho $\mathbf f$ là hàm khả vi nhận giá trị là số hoặc vector, và $M$ là một số sao cho $\lVert J_{\mathbf f}(\mathbf x)\,\mathbf v\rVert\le M\lVert\mathbf v\rVert$ với mọi điểm $\mathbf x$ trên đoạn thẳng và mọi mũi tên $\mathbf v$. Khi đó
> $$\lVert\mathbf f(\mathbf b)-\mathbf f(\mathbf a)\rVert\le M\,\lVert\mathbf b-\mathbf a\rVert.$$
>
> **Độ dốc bằng 0.** Nếu $J_{\mathbf f}=0$ ở mọi điểm của một miền mở và liên thông đường thì $\mathbf f$ là hàm hằng trên miền ấy.

Chữ đậm là điểm hoặc mũi tên, hai cặp gạch đứng là độ dài của mũi tên. Trong định lý, $f$ là độ cao. Trong bất đẳng thức, ma trận độ dốc $J_{\mathbf f}(\mathbf x)$ (5.2) biến một bước nhỏ thành thay đổi của mọi giá trị, và $M$ cho biết thay đổi ấy dài nhiều nhất gấp mấy lần bước đi. Giả sử ma trận có hai hàng $(2;\ 0)$ và $(0;\ 1)$. Ma trận này biến mũi tên $(1;\ 0)$ thành $(2;\ 0)$, và biến $(0{,}6;\ 0{,}8)$, cũng dài 1, thành $(1{,}2;\ 0{,}8)$, dài khoảng $1{,}44$. Không mũi tên nào dài ra quá gấp đôi, nên ở đây có thể lấy $M=2$. Với độ cao, $M$ là độ dốc lớn nhất, với Oliver trên bánh xe, $M$ là tốc độ lớn nhất. "Mở" nghĩa là không kể phần mép, còn "liên thông đường" nghĩa là ở bên trong miền, từ một điểm bất kỳ đi tới được mọi điểm khác.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Định lý giá trị trung bình | Khoảng hở lớn nhất giữa mặt đất và sợi dây | Tìm chỗ dốc đúng bằng mức trung bình |
| Bất đẳng thức giá trị trung bình | Tấm biển: nhiều nhất 300 mét | Chặn mức thay đổi bằng độ dốc lớn nhất |
| Nhiều giá trị | Bàn chân Oliver giơ ngoài vành bánh xe | Đừng tìm một chỗ cho tất cả |
| Nhìn theo một hướng | Cái bóng trên đoạn thẳng | Biến nhiều con số thành một |
| Đường phải nằm bên trong | Bức tường trên con dốc | Biết khi nào lời hứa không còn đúng |
| Độ dốc bằng 0 | Móng ngựa và hai bãi cỏ | Biết khi nào độ cao không đổi |

## Thử nghĩ xem

1. Một con đường thẳng dài 3 km, không chỗ nào lên hay xuống quá 80 mét trên một kilômét. Đầu đường ở độ cao 900 mét. Cuối đường nằm trong khoảng độ cao nào?
2. Một lối đi lên 100 mét trên một kilômét trong nửa kilômét đầu, rồi 300 mét trên một kilômét trong nửa kilômét sau. Độ dốc trung bình là bao nhiêu? Có chỗ nào dốc đúng như thế không?
3. Oliver ngồi trên bánh xe một phần ba vòng. Trên vành cậu đi được bao xa, và đo theo đường thẳng thì cậu cách chỗ cũ bao xa?

::: {.answers}
**Lời giải.** 1. Lên hoặc xuống nhiều nhất $3\cdot80=240$ mét, vậy cuối đường ở độ cao từ 660 đến 1140 mét. 2. Lối đi lên $50+150=200$ mét trên một kilômét, nên độ dốc trung bình là 200. Không chỗ nào dốc như thế. Tại chỗ gãy ở giữa, lối đi không có độ dốc, nên điều kiện của định lý không được thỏa mãn. 3. Trên vành là $12{,}57:3=4{,}19$ mét. Hai đoạn nối tâm với hai chỗ ngồi tạo thành góc 120 độ, nên đoạn thẳng dài $2\cdot2\cdot\sin60°$, khoảng $3{,}46$ mét, tức là ngắn hơn.
:::

## Ghi chú lịch sử

**Định lý của một người hay nghi ngờ.** Năm 1691, Michel Rolle công bố trường hợp sợi dây nằm ngang: nếu một đường cong không đứt quãng bắt đầu và kết thúc ở cùng độ cao, và ở khoảng giữa chỗ nào cũng có độ dốc, thì ở khoảng giữa có chỗ độ dốc bằng 0. Khoảng hở của Alice chính là một đường cong như thế. Bản thân Rolle lại không tin vào phép tính vi phân mới mẻ. Từ năm 1700, ông tranh luận về chuyện này với Pierre Varignon ở Viện Hàn lâm Paris, và gọi phép tính ấy là một mớ ngụy biện khéo léo. Cuối cùng ông thừa nhận mình sai. Mãi về sau định lý mới mang tên ông. Nhà sử học Florian Cajori tìm thấy tên gọi ấy lần đầu ở Moritz Wilhelm Drobisch năm 1834, rồi ở Giusto Bellavitis năm 1846.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Michel Rolle", MacTutor History of Mathematics Archive; "Earliest Known Uses of Some of the Words of Mathematics (R)", bộ sưu tập của Jeff Miller, mục "Rolle's theorem".*
