---
title: Con đường không bỏ sót độ cao nào
form: 2
quote: "Cánh cửa đề một nghìn mét thì tôi có rồi. Giờ chỉ còn thiếu một nghìn mét."
by: "Bác Imsoll dẫn đường, lưng cõng cánh cửa"
---

Căn lều được cõng từ thung lũng lên thành bốn mươi ba mảnh, và mảnh duy nhất đã hoàn chỉnh là tấm biển đồng gắn trên cửa. Biển đề: **1000 m**. Chẳng ai hỏi ý kiến quả núi trước. Hội leo núi đã trả tiền đồng, tính theo từng chữ, nên phần còn lại là việc của bác Imsoll dẫn đường: căn lều phải đứng bên con đường mòn, ở độ cao đúng một nghìn mét.

Bác Imsoll là một ông già quàng khăn xám, xong việc này mới làm sang việc khác. Bác đặt cánh cửa xuống. Rồi bác ngồi lên cánh cửa. Rồi bác mới kể cho Alice và Oliver nghe những gì người ta biết về con đường. Đường bắt đầu ở một cây cầu, độ cao 800 mét. Đường kết thúc ở một nhà nguyện, độ cao 1300 mét. Trên bản đồ, đường dài 3200 mét, và chưa ai từng ghi lại các độ cao ở giữa.

"800 thì thấp quá, 1300 thì cao quá," Oliver nói. "Vậy là 1000 phải nằm đâu đó dọc đường."

"Cháu thấy nó ở đấy rồi à?" bác Imsoll hỏi.

Oliver chưa thấy. Cậu chỉ chắc chắn thế, giống như trong bóng tối ta chắc chắn vẫn còn một bậc thang nữa, ngay trước khi bước hụt. Một con đường đi từ 800 lên 1300 có buộc phải qua 1000 không? Biết đâu đường lại bỏ sót đúng cái độ cao mà người ta đang cần? Và nếu quả có chỗ ấy, làm sao tìm ra mà không phải đo cả con đường?

## Nửa đường, rồi nửa của nửa đường

Gọi $x$ là khoảng cách từ cây cầu, tính bằng mét trên bản đồ, và $h(x)$ là độ cao của con đường tại chỗ ấy. Như vậy $h$ là một **hàm số**: mỗi chỗ ứng với đúng một độ cao. Ta mới biết hai giá trị, $h(0)=800$ và $h(3200)=1300$.

![Hình 1. Tất cả những gì biết được vào buổi sáng: hai độ cao. Đường nét đứt là độ cao ghi trên tấm biển. Con đường có buộc phải gặp đường nét đứt không?](figs/01-vi.svg)

Oliver được giao chiếc cao kế. Đó là một chiếc khí áp kế đã được dạy cho nói bằng mét: càng lên cao, không khí đè xuống càng nhẹ. Cậu muốn cứ mỗi bước lại ngó cao kế một lần. Nhưng bác Imsoll bảo cậu đi thẳng đến giữa đường, đến $x=1600$. Ở đó cao kế chỉ 993. Chưa tới 1000.

Mới đọc một lần mà đã bớt được nửa công việc. Nửa đầu của con đường đi từ chỗ chưa tới đến một chỗ cũng chưa tới, nên không ai nói được gì về nửa ấy. Nửa sau đi từ chỗ chưa tới đến chỗ đã vượt, nên cũng đáng tin như cả con đường lúc đầu. Oliver giữ lại nửa sau, đi đến giữa nửa ấy và nhìn cao kế lần nữa.

| Đoạn đang giữ | Điểm giữa | Độ cao ở đó | Giữ tiếp |
|---|---:|---:|---|
| 0 đến 3200 | 1600 | 993, chưa tới | nửa bên phải |
| 1600 đến 3200 | 2400 | 1062, đã vượt | nửa bên trái |
| 1600 đến 2400 | 2000 | 987, chưa tới | nửa bên phải |
| 2000 đến 2400 | 2200 | 1014, đã vượt | nửa bên trái |
| 2000 đến 2200 | 2100 | 996, chưa tới | nửa bên phải |
| 2100 đến 2200 | 2150 | 1006, đã vượt | nửa bên trái |

Cách làm này gọi là **chia đôi**, và chỉ có một quy tắc: giữ lại nửa có đầu trái chưa tới 1000 và đầu phải đã tới hoặc đã vượt 1000. Dù cao kế ở điểm giữa chỉ bao nhiêu, vẫn luôn có một nửa như thế. Nếu điểm giữa chưa tới 1000, điểm ấy thành đầu trái mới. Nếu đã tới hoặc đã vượt, điểm ấy thành đầu phải mới.

![Hình 2. Những đoạn Oliver giữ lại. Đoạn dưới dài bằng nửa đoạn trên. Đầu trái chưa tới 1000, đầu phải đã tới hoặc đã vượt.](figs/02-vi.svg)

Đọc thêm ba lần, ở 2125, 2112,5 và 2118,75, cậu được 1001, 998,5 và 999,75. Đoạn còn lại đi từ 2118,75 đến 2125, tức là dài 6,25 mét. Căn lều dài 7 mét. Đặt một căn lều 7 mét trùm lên một đoạn 6,25 mét thì chỗ cần tìm nằm ở đâu trong đoạn cũng được che kín.

"Thế là xong," bác Imsoll nói rồi đứng dậy khỏi cánh cửa.

## Vì sao chỗ ấy không trốn được

Với thợ dựng lều, đến đây là xong. Với Alice thì chưa. Căn lều che kín chỗ cần tìm, nhưng trước hết chỗ ấy phải có thật đã. Chia đôi một nghìn lần thì được một nghìn đoạn ngắn, mà không đoạn nào nói rằng bên trong có một nơi cao đúng 1000. Một bảng số dài cho ta lý do để hy vọng, chưa phải là một chứng minh.

Vậy ta chia tiếp, không phải bằng chân mà trong ý nghĩ, và không bao giờ dừng. Đoạn sau nằm trong đoạn trước, và độ dài của chúng giảm dần về 0. Ở truyện 1.6 ta đã gặp những đoạn lồng nhau như thế: có đúng một điểm nằm trong tất cả các đoạn. Gọi điểm ấy là $c$. Con đường tại $c$ cao bao nhiêu?

Giả sử có người bảo: "994 mét." Tức là còn thấp hơn 6 mét. Bây giờ mới cần đến việc con đường không có chỗ nhảy bậc, và cần nhớ lại điều đó nghĩa là gì ở Chương 5. Đó là một cuộc cá cược. Bạn ra một sai số, nhỏ bao nhiêu tùy bạn, và tôi phải tìm được một quãng đường quanh $c$ mà trên đó độ cao chỉ lệch khỏi $h(c)$ ít hơn sai số ấy. Nếu lần nào tôi cũng tìm được, hàm số **liên tục** tại $c$.

Alice ra sai số 5 mét. Con đường liên tục, nên phải có một quãng như thế, chẳng hạn 20 mét về mỗi phía của $c$. Trên cả quãng ấy, độ cao nằm giữa 989 và 999. Nghĩa là cả quãng ấy đều chưa tới 1000.

![Hình 3. Nếu độ cao tại $c$ là 994 thì cả một quãng quanh $c$ đều chưa tới 1000. Nhưng khi chia đủ nhỏ, cả đoạn sẽ nằm gọn trong quãng ấy, mà đầu phải của đoạn thì không được phép chưa tới.](figs/03-vi.svg)

Trong khi đó các đoạn của ta cứ khép lại quanh $c$. Sau tám lần chia, đoạn chỉ còn dài 12,5 mét và vẫn chứa $c$, nên cả đoạn nằm gọn trong quãng kia. Thế thì đầu phải của đoạn cũng chưa tới 1000. Mà điều này không thể xảy ra, vì theo quy tắc, không đầu phải nào chưa tới 1000 cả.

Nếu quãng quanh $c$ ngắn hơn 20 mét, ta chia thêm vài lần nữa, và chia thì bao nhiêu lần cũng được. Nếu có người không nói 994 mà nói 999,9, Alice ra sai số 0,05 thay vì 5. Còn nếu có người bảo $c$ cao quá 1000 thì chuyện y như vậy xảy ra ở phía bên kia: đầu trái cũng sẽ vượt 1000, mà không đầu trái nào vượt cả. Độ cao tại $c$ không thể thấp hơn 1000, cũng không thể cao hơn 1000. Chỉ còn lại một con số.

Trên con đường này, chỗ ấy ở $x=2120$. Không lần chia nào rơi trúng vào đó, vì cắt 3200 thành một nửa, một phần tư, một phần tám và tiếp nữa thì không bao giờ gặp 2120. Các đoạn chỉ khép lại quanh chỗ ấy từ hai phía. Như thế đã đủ để chứng minh rằng chỗ ấy có thật.

Trong lý lẽ này không có gì dính dáng đến núi. Lý lẽ ấy dùng được cho mọi hàm số không có chỗ nhảy bậc trên một đoạn có đủ hai đầu, và cho mọi giá trị nằm giữa hai giá trị ở hai đầu. Đây là **định lý giá trị trung gian**. "Trung gian" nghĩa là ở giữa, và định lý hứa rằng không giá trị nào ở giữa bị bỏ sót.

## Ba con đường bỏ sót thật

Lý lẽ trên dùng đến ba điều. Bỏ đi một điều là lời hứa mất hiệu lực.

| Ta đã dùng | Nếu thiếu | Hỏng ở đâu |
|---|---|---|
| Độ cao không nhảy bậc | Tại một chỗ, đường nhảy từ 996 lên 1010 | Quanh $c$ không có quãng nào mà mọi độ cao đều gần $h(c)$ |
| Con đường liền một mạch | Một khúc đường bị rào lại | $c$ có thể nằm trong khúc bị rào |
| Trục số có đủ mọi điểm | Có người chỉ cho dùng phân số để ghi khoảng cách | Các đoạn khép lại quanh một điểm không có mặt |

![Hình 4. Ba cách để bỏ sót một độ cao: nhảy bậc, thiếu một khúc, và trục số chỉ có phân số.](figs/04-vi.svg)

Cách thứ ba nghe xa vời, nhưng lại lâu đời nhất. Lấy hàm số $x^2$ với $x$ từ 1 đến 2. Giá trị đi từ 1 đến 4, nên số 2 nằm ở giữa. Nếu chỉ được dùng phân số, đường cong sẽ đi từ dưới 2 lên trên 2 mà không lúc nào bằng 2, vì không phân số nào có bình phương bằng 2. Đó là lý do Chương 1 đã tốn bao công sức để lấp các lỗ hổng trên trục số. Người đi đường được yên tâm là nhờ những lỗ hổng ấy đã được lấp.

## Hai chỗ còn tốt hơn

Tối đầu tiên, căn lều đã đứng đó, đủ bốn mươi ba mảnh, tấm biển nằm trên cửa. Gió tìm thấy căn lều ngay lập tức. Gần đấy lại chẳng có suối, thế là Oliver bị sai xuống dốc lấy nước. Cậu mang theo cả cao kế, vì đã quen tay.

::: {.verse}
**Tấm biển trên cửa**

| Tiền đồng đã trả đủ,
| Biển đồng đã gắn xong.
| "Một nghìn mét", biển bảo,
| Lều đâu dám cãi không.
|
| Chia đôi rồi chia nữa,
| Đến chín lượt mới ra.
| Bốn mươi ba mảnh gỗ
| Ghép thành một mái nhà.
|
| Oliver xuống dốc
| Tìm nước, gặp suối trong.
| Cao kế: "Một nghìn mét!"
| Cậu giấu kín trong lòng.
|
| Thấp hơn một quãng nữa,
| Đầy nắng với dâu tươi.
| "Có ít nhất một chỗ",
| Nghe kỹ mới buồn cười.
:::

Con đường đâu phải một cái thang. Đường leo qua một cái gò cao 1026 mét, xuống một chỗ trũng 974 mét, rồi mới leo tiếp. Vì thế đường ở độ cao 1000 mét tới ba lần: cách cây cầu chừng 1056 mét, rồi 1550 mét, rồi 2120 mét.

![Hình 5. Toàn bộ con đường. Đường gặp độ cao trên tấm biển ba lần, còn cách chia đôi chỉ tìm ra một. Tính đến vạch xám thì cả hai đầu đều chưa tới 1000.](figs/05-vi.svg)

Chỗ này đáng nhìn kỹ, vì đây là những điều định lý không nói. Định lý nói rằng có *ít nhất một* chỗ. Định lý không nói có bao nhiêu chỗ, cũng không nói bạn sẽ gặp chỗ nào.

Hãy nhìn thêm 1800 mét đầu, tính đến vạch xám. Quãng ấy bắt đầu ở 800 và kết thúc ở 974. Cả hai đầu đều chưa tới, nên định lý im lặng, và buổi sáng Oliver không trông cậy vào nửa đường đã bỏ đi là phải. Nhưng im lặng không có nghĩa là "không có". Trong 1800 mét ấy, con đường ở độ cao 1000 hai lần.

## Một phương trình cũng leo con đường này

Người không có lều để dựng thì cần định lý này làm gì? Đây là một phương trình mà các mẹo học ở trường đều chịu thua:

$$x^3-x-1=0$$

Gọi vế trái là $p(x)$. Ta có $p(1)=-1$, còn thấp hơn 0, và $p(2)=5$, đã vượt 0. Một đa thức chỉ gồm phép nhân và phép cộng nên không có chỗ nhảy bậc. Vậy ở đâu đó giữa 1 và 2, đa thức bằng đúng 0. Ta biết điều này khi còn chưa tìm được gì. Và chia đôi sẽ đưa ta đến gần chỗ ấy bao nhiêu tùy ý:

| Đoạn đang giữ | Điểm giữa | Giá trị $p$ ở đó, khoảng |
|---|---:|---:|
| 1 đến 2 | 1,5 | 0,875 |
| 1 đến 1,5 | 1,25 | −0,297 |
| 1,25 đến 1,5 | 1,375 | 0,225 |
| 1,25 đến 1,375 | 1,3125 | −0,052 |
| 1,3125 đến 1,375 | 1,34375 | 0,083 |
| 1,3125 đến 1,34375 | 1,328125 | 0,015 |

Sau sáu bước, đáp số nằm giữa 1,3125 và 1,328125. Đáp số ấy vào khoảng 1,3247. Số làm cho hàm số bằng 0 gọi là **nghiệm** của hàm số.

![Hình 6. Đường cong $x^3-x-1$ đi từ dưới 0 lên trên 0. Đường cong không nhảy bậc, nên phải cắt trục ngang ở đâu đó giữa 1 và 2.](figs/06-vi.svg)

Chia đôi hai mươi lần thì một đoạn dài 1 còn ngắn hơn một phần triệu, vì $2^{20}$ lớn hơn một triệu. Nhiều chương trình máy tính làm việc theo cách này, hoặc khởi đầu theo cách này. Cách này chỉ có một điểm yếu, và Oliver đã biết điểm yếu ấy từ chiếc cao kế. Khi đã gần đích, số chỉ gần bằng 1000, và một sai số nhỏ của dụng cụ có thể biến "chưa tới" thành "đã vượt". Một khi độ chênh còn nhỏ hơn sai số, chia đôi thêm chỉ là đi bộ thêm.

## Con đường đã đi

![Hình 7. Từ hai lần đọc đến một chỗ chắc chắn có thật. Ô cuối là những điều định lý để ngỏ.](figs/07-vi.svg)

Buổi tối, bác Imsoll đọc lại tờ chỉ dẫn, xem có dòng nào nhắc đến nước không. Không có. Alice viết vào mặt sau tờ giấy:

::: {.verse}
**Chia đôi**

| Đầu này chưa tới nghìn cao,
| Đầu kia đã vượt, bước vào giữa ngay.
| Nửa nào còn chỗ đổi thay,
| Giữ nguyên nửa ấy, nửa này bỏ qua.
| Chia hoài, chỗ ấy hiện ra,
| Độ cao chẳng lệch, đúng là một nghìn.
| Gặp đường đứt khúc thì xin
| Đi xem tận chỗ, chớ tin lời đồn.
| Hai đầu cùng thấp, đừng buồn:
| Biết đâu ở giữa có cồn đất cao.
:::

"Mai bác lại xuống núi," bác Imsoll nói. Hôm nay bác rời cây cầu lúc tám giờ và đến nhà nguyện lúc bốn giờ chiều. Mai bác cũng rời nhà nguyện lúc tám giờ, mà bác xuống dốc thì nhanh hơn lên dốc. Liệu có một chỗ nào mà cả hai ngày bác đều đi qua vào cùng một giờ không? Oliver bảo không, và đem quả trứng bữa sáng của mình ra cược. Đó là câu chuyện tiếp theo.

## Bí mật toán học

> **Định lý giá trị trung gian.** Cho $f$ liên tục trên đoạn $[a,b]$ và $y$ là một số nằm giữa $f(a)$ và $f(b)$. Khi đó tồn tại $c\in[a,b]$ sao cho $f(c)=y$.
>
> **Trường hợp riêng.** Nếu $f$ liên tục trên $[a,b]$ và $f(a)<0<f(b)$, hoặc $f(a)>0>f(b)$, thì $f$ có nghiệm trong $[a,b]$.
>
> **Phương pháp chia đôi.** Sau $n$ lần chia, đoạn còn lại dài $\dfrac{b-a}{2^n}$. Độ dài ấy không quá $\tau$ ngay khi $2^n\ge\dfrac{b-a}{\tau}$.
>
> **Ảnh của một khoảng là một khoảng.** Nếu $f$ liên tục trên một khoảng $I$ thì tập hợp mọi giá trị của $f$ lại là một khoảng, hoặc chỉ là một điểm.

Cách đọc các ký hiệu: $[a,b]$ là đoạn từ $a$ đến $b$, gồm mọi số từ $a$ đến $b$, kể cả hai đầu. Dấu $\in$ đọc là "thuộc". Chữ Hy Lạp $\tau$ đọc là "tau", là sai số mà ta chấp nhận. Chữ **khoảng** trong câu cuối dùng theo nghĩa rộng: một phần của trục số không có lỗ hổng, lấy cả hai đầu, bỏ đầu, hay dài vô tận đều được.

Câu cuối chính là định lý nói lại bằng lời khác. Hàm số đã nhận hai giá trị thì cũng nhận mọi giá trị ở giữa, nên tập các giá trị không có lỗ hổng. Nếu $f(a)$ lớn hơn $f(b)$, chứng minh vẫn như cũ, chỉ đổi chỗ "chưa tới" và "đã vượt". Chứng minh kết thúc đúng như trong truyện. Gọi $c$ là điểm nằm trong mọi đoạn. Nếu $f(c)<y$ thì $f$ nhỏ hơn $y$ trên cả một quãng quanh $c$, và một đoạn đủ ngắn sẽ nằm gọn trong quãng ấy cùng với đầu phải của đoạn. Nếu $f(c)>y$ thì đến lượt đầu trái. Cả hai đều không thể xảy ra, nên $f(c)=y$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Giá trị trung gian | Đường từ 800 lên 1300 phải gặp độ cao trên tấm biển | Biết chắc có chỗ cần tìm, có nghiệm, trước khi đi tìm |
| Chia đôi | Đoạn giữ lại có một đầu chưa tới, một đầu đã tới | Tìm chỗ ấy chính xác đến đâu tùy ý |
| Vì sao có chỗ ấy | Một điểm còn thấp sẽ kéo cả quãng xung quanh thấp theo | Tin vào lý lẽ chứ không chỉ tin bảng số |
| Ba điều kiện | Bậc nhảy, khúc đường bị rào, trục số chỉ có phân số | Biết khi nào không có lời hứa |
| Ít nhất một | Con suối và bụi dâu cũng ở độ cao 1000 | Tìm được một chỗ rồi vẫn nhớ có thể còn chỗ khác |
| Hai đầu cùng thấp | Cái gò nằm giữa 800 và 974 | Im lặng không có nghĩa là không có |

## Thử nghĩ xem

1. Mùa xuân bạn thấp hơn bạn mình, đến mùa thu bạn đã cao hơn. Có hôm nào hai người cao đúng bằng nhau không? Bạn đã dùng điều gì?
2. Hàm số $x^5-3x+1$ nhận các giá trị $-25$, $3$, $1$, $-1$, $27$ tại $x=-2,-1,0,1,2$. Bạn chắc chắn được bao nhiêu nghiệm?
3. Cao kế có thể sai nửa mét. Oliver đọc được 999,75 và bảo "chưa tới". Có thể sai ở đâu, và vì sao với căn lều thì không hề gì?

::: {.answers}
**Lời giải.** 1. Có, nếu ta coi người ta cao lên chứ không nhảy vọt lên. Lấy chiều cao của bạn trừ chiều cao của người kia. Hiệu ấy âm vào mùa xuân, dương vào mùa thu và thay đổi liên tục, nên có lúc bằng 0. 2. Ba. Dấu đổi giữa $-2$ và $-1$, giữa $0$ và $1$, giữa $1$ và $2$, mỗi lần đổi dấu phải có một nghiệm. Ở những đoạn không đổi dấu thì định lý im lặng, nên từ riêng bảng này ta chỉ nói được "ít nhất ba". 3. Độ cao thật có thể đã nhỉnh hơn 1000 một chút. Khi đó cậu giữ nhầm nửa, và chỗ cần tìm nằm ngay bên ngoài nửa ấy. Nhưng cậu chỉ có thể nhầm ở nơi độ cao lệch khỏi 1000 không quá nửa mét. Vì thế căn lều chỉ đứng chệch chỗ đúng một chút, và độ cao chỉ sai chừng nửa mét. Không vị khách nào nhận ra.
:::

## Ghi chú lịch sử

**Vị linh mục chứng minh điều ai cũng biết.** Bernard Bolzano, một linh mục ở Praha, muốn được giới học giả biết đến nhiều hơn. Ông bèn quyết định in vài bài viết có nhan đề dễ gây chú ý. Một bài ra năm 1817, nhan đề mở đầu bằng mấy chữ "Chứng minh thuần túy giải tích". Trong đó ông chứng minh định lý giá trị trung gian chỉ bằng các con số, không dựa vào hình vẽ một đường cắt một đường khác. Ông còn phải hỏi trước đã: một con số là gì? Kế hoạch đặt nhan đề không thành công. Mãi sau khi ông mất vào năm 1848, các ý tưởng của ông mới được nhiều người biết. Hẳn ông sẽ mến bác Imsoll, người không chịu tin có một chỗ khi chưa ai nêu được lý do.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Bernard Bolzano", MacTutor History of Mathematics, Đại học St Andrews.*

**Chiếc cao kế năm 1648.** Ngày 19 tháng 9 năm 1648, Florin Périer mang một ống thủy tinh chứa thủy ngân lên Puy de Dôme, một ngọn núi ở Pháp. Người nhờ ông làm việc này là Blaise Pascal, em vợ ông. Dưới thung lũng, cột thủy ngân cao 26 inch và ba vạch rưỡi, mỗi inch có mười hai vạch. Trên đỉnh núi, cột ấy chỉ còn 23 inch và 2 vạch. Périer viết rằng kết quả này khiến mọi người ngây ngất vì thán phục và kinh ngạc. Một ống thứ hai ở lại thung lũng, có một linh mục trông suốt cả ngày. Nếu trên đường lên núi thủy ngân hạ xuống mà không nhảy bậc, thì trên sườn núi có một chỗ cột thủy ngân cao đúng 25 inch, dù không ai nhìn vào ống đúng lúc ấy.

*Nguồn: F. Cajori, "History of Determinations of the Heights of Mountains", Isis 12, 1929.*
