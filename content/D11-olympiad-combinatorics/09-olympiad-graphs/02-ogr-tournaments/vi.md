---
title: Ai thắng ai?
form: 2
quote: "Mùa này tôi đã có chủ bốn lần, lần nào người ta cũng bảo tôi nặng hơn lần trước."
by: "Chiếc cúp, nói rất khẽ"
---

Chiếc cúp có một cái quai, và năm người đang cùng nắm lấy nó. Suốt tuần họ đã đấu vật, ai cũng gặp mỗi người còn lại đúng một trận. Ở võ đài này không có hòa: đấu đến khi một người nằm ngửa mới thôi. Giờ cả mười trận đã xong, ai cũng biết chắc cúp thuộc về người nào. Chỉ có điều mỗi người biết chắc một người khác nhau.

Magnus thắng ba trận, không ai thắng nhiều bằng anh. Anh to như cánh cửa, và đã buông tay ngay từ đầu vì sợ bóp méo cái cúp. Ông thợ may thì bé nhỏ, nhưng ông đã thắng Magnus. Bác thợ bánh đã thắng ông thợ may. Bác làm vườn đã thắng cả bác thợ bánh lẫn ông thợ may. Còn anh thủy thủ đã thắng bác làm vườn. Đó là trận thắng duy nhất của anh, nhưng anh kể lại rất hay.

Trên cúp có dòng chữ cổ: *Dành cho ai có câu đáp với mọi người.* Giáo sư Abel đeo kính, đọc dòng chữ nhỏ dưới đế. Có câu đáp với một người nghĩa là nói được một trong hai câu:

- Tôi đã thắng anh, hoặc
- Tôi đã thắng một người từng thắng anh.

Vậy có hai câu hỏi. Dù kết quả ra sao, có phải lúc nào cũng có một người như thế không? Và làm sao tìm ra người ấy mà không phải xét từng câu đáp của từng người?

![Hình 1. Mười mẩu giấy ghi kết quả trong tuần, và chiếc cúp.](figs/01-vi.svg)

Ở nhà bạn có thể chơi một tuần như vậy mà không phải vật nhau. Hãy chấm năm điểm, rồi tung đồng xu cho từng cặp điểm để chọn đầu nào của đoạn nối có mũi tên. Sau đó tìm một điểm có câu đáp với bốn điểm kia.

## Cọc và mũi tên

Mười mẩu giấy thì khó nhìn. Khu trò chơi có sẵn một tấm bảng, và cô bé Alice vẽ thêm một hình cho tấm bảng ấy: năm cái cọc, hai cọc nào cũng có một sợi dây. Lần này dây phải có chiều. Mũi tên của cô đi từ người thắng đến người thua.

| Người thắng | đã thắng những ai | Số trận thắng |
|---|---|:-:|
| Magnus | thợ bánh, thủy thủ, làm vườn | 3 |
| Thợ bánh | thủy thủ, thợ may | 2 |
| Làm vườn | thợ bánh, thợ may | 2 |
| Thợ may | Magnus, thủy thủ | 2 |
| Thủy thủ | làm vườn | 1 |

![Hình 2. Bên trái là bảng kết quả, bên phải là mũi tên từ người thắng đến người thua. Hai bên cùng nói mười điều như nhau.](figs/02-vi.svg)

Ở đây nhiều thứ đã bị bỏ đi: trận đấu dài bao lâu, ồn đến đâu, đêm trước ai mất ngủ. Chỉ còn giữ lại ai thắng trong mỗi cặp. Đồ thị mà hai đỉnh nào cũng được nối bằng đúng một mũi tên gọi là **đồ thị thi đấu**. Số mũi tên đi ra từ một cọc gọi là **điểm** của cọc ấy, và ở đây chính là số trận thắng. Mỗi trận đem lại một trận thắng cho một người. Vì thế tổng các điểm luôn bằng số trận, ở đây là $3+2+2+2+1=10=\frac{5\cdot4}2$.

Nhìn vào hình, dòng chữ trên cúp ngắn hẳn lại. Một người có câu đáp với mọi người nếu từ người ấy ta đến được mỗi cọc khác bằng một mũi tên, hoặc bằng hai mũi tên đi nối nhau. Người như vậy gọi là **vua** của đồ thị thi đấu. Ông vua này không liên quan gì đến quân vua trong cờ.

## Cứ đi lên mãi thì đi vòng quanh

Oliver có một cách hay để tìm người giỏi nhất. Lấy một người bất kỳ, hỏi xem ai đã thắng người ấy. Người đó hẳn giỏi hơn. Rồi lại hỏi ai đã thắng người đó, và cứ lên như thế cho đến khi không còn ai ở trên.

Nếu có một người thắng cả bốn người kia thì cách này có thể dừng ở người ấy. Nhưng hãy nhìn bảng. Thủy thủ thua Magnus. Magnus thua thợ may. Thợ may thua thợ bánh. Mà thợ bánh lại thua Magnus, đúng chỗ Oliver đã đứng hai bước trước. Cậu đi lên, lên nữa, rồi gặp lại chỗ cũ, như người leo cầu thang xoáy mà lại nhặt được chính cái mũ của mình.

![Hình 3. Đường đi của Oliver. Mỗi lần cậu sang một người đã thắng người trước đó. Magnus, thợ may và thợ bánh tạo thành một vòng.](figs/03-vi.svg)

Chỗ hỏng nằm ở chữ "giỏi hơn". Với các con số, số thứ nhất lớn hơn số thứ hai, số thứ hai lớn hơn số thứ ba, thì số thứ nhất lớn hơn số thứ ba. Còn với các trận đấu thì chẳng ai hứa như vậy. Magnus thắng thợ bánh, thợ bánh thắng thợ may, và thợ may thắng Magnus.

::: {.verse}
**Lời ông thợ may**

| Tôi thua bác thợ bánh mì,
|     Bác làm vườn cũng chẳng vì nể nhau.
| Nhưng anh to nhất hôm sau
|     Bị tôi quật ngã ngửa đầu, lạ chưa.
|
| Hai người kia lại từng thua
|     Chính anh to ấy, tôi vừa đủ câu.
| Tôi bưng chiếc cúp nặng, sâu,
|     Người tôi bé tí, uống lâu vẫn còn.
:::

## Chọn người thắng nhiều nhất

Đi theo mũi tên thì bị vòng quanh. Nhưng điểm là những con số, mà trong mấy con số thì bao giờ cũng có số lớn nhất. Alice bèn chọn người có nhiều trận thắng nhất. Nếu có vài người cùng nhiều nhất thì chọn một trong số đó. Ở đây là Magnus với ba trận. Anh có câu đáp với mọi người không?

Anh đã thắng ba người. Chỉ còn ông thợ may, người đã thắng anh. Khi nào thì Magnus không có câu đáp với ông thợ may? Khi trong ba người thua Magnus không ai từng thắng ông thợ may. Võ đài này không có hòa, nên khi đó ông thợ may đã thắng cả ba người ấy, và thắng cả Magnus. Thế là bốn trận thắng, hơn Magnus một trận. Nhưng không ai thắng nhiều hơn Magnus. Vậy trong ba người ấy phải có người đã thắng ông thợ may. Nhìn bảng thì có đến hai người, thợ bánh và làm vườn.

Ý nghĩ này không dựa vào tên ai, cũng không dựa vào số năm. Gọi $K$ là một người có nhiều trận thắng nhất, và $s$ là số trận ấy. Giả sử $K$ không có câu đáp với một người $X$. Khi đó $X$ đã thắng $K$. Và $X$ đã thắng cả $s$ người thua $K$, vì nếu không thì một trong những người ấy chính là câu đáp. Vậy $X$ có ít nhất $s+1$ trận thắng. Điều này trái với cách chọn $K$, nên không có người $X$ nào như thế. **Ai có nhiều trận thắng nhất thì người ấy là vua.**

![Hình 4. Nếu K không có câu đáp với X thì X đã thắng mọi người thua K, và thắng cả K. Khi ấy X hơn K một trận thắng.](figs/04-vi.svg)

Thế là trả lời xong cả hai câu hỏi. Lúc nào cũng có một người như vậy, và ta không cần so từng câu đáp. Chỉ cần đếm số trận thắng.

## Bốn vua một cúp

Oliver muốn biết có phải chỉ mình Magnus là vua không. Cậu dò bảng xem bốn người còn lại.

| Ai | Tự mình thắng | Nhờ qua người khác | Không có câu đáp với |
|---|---|---|---|
| Magnus | thợ bánh, thủy thủ, làm vườn | thợ may (qua thợ bánh) | không ai |
| Thợ may | Magnus, thủy thủ | thợ bánh, làm vườn (qua Magnus) | không ai |
| Thợ bánh | thủy thủ, thợ may | làm vườn (qua thủy thủ), Magnus (qua thợ may) | không ai |
| Làm vườn | thợ bánh, thợ may | thủy thủ, Magnus (qua thợ may) | không ai |
| Thủy thủ | làm vườn | thợ bánh, thợ may (qua làm vườn) | Magnus |

Bốn ông vua đứng quanh một chiếc cúp, chỉ có anh thủy thủ không phải là vua. Ai thắng nhiều nhất thì là vua, nhưng làm vua không nhất thiết phải thắng nhiều nhất: ông thợ may chỉ có hai trận.

Đông như thế là có lý do. Nếu một người đã thắng tất cả thì chỉ mình người ấy là vua, vì không ai có câu đáp với người ấy. Nếu không ai thắng tất cả, ta lấy một vua $K$. Có người đã thắng $K$. Bây giờ chỉ nhìn nhóm những người đã thắng $K$ và các trận giữa họ với nhau, rồi chọn trong nhóm nhỏ này một người $L$ có nhiều trận thắng nhất. Như vừa thấy, $L$ có câu đáp với mọi người trong nhóm. $L$ đã thắng $K$. Và qua $K$, $L$ có câu đáp với tất cả những người thua $K$. Vậy $L$ cũng là vua. Làm lại như thế với $L$: trong những người đã thắng $L$ lại có một vua. Người này không phải là $K$, vì $K$ đã thua $L$. Vậy có ít nhất ba vua. Lấy $K$ là Magnus thì $L$ là ông thợ may, rồi đến bác làm vườn.

Một tuần với năm đô vật có mười trận, mỗi trận có hai kết quả. Vậy có $2^{10}=1024$ bảng kết quả khác nhau. Đã có người xem hết từng bảng và đếm số vua:

| Số vua | 1 | 2 | 3 | 4 | 5 |
|---|:-:|:-:|:-:|:-:|:-:|
| Số bảng kết quả | 320 | 0 | 520 | 120 | 64 |

## Tấm ảnh chung

Còn phải chụp một tấm ảnh. Ông thợ ảnh muốn cả năm người đứng thành một hàng dọc, và trừ người cuối ra, ai cũng đứng ngay trước một người mình đã thắng. Ông không tin là mấy người này xếp được như thế.

Lúc nào cũng xếp được. Ta gọi từng người một. Ai mới đến thì đi từ đầu hàng xuống, và dừng lại ngay trước người đầu tiên mà mình đã thắng. Nếu không gặp ai như vậy thì xuống đứng cuối hàng.

| Ai đến | Hàng người sau đó, từ đầu đến cuối |
|---|---|
| Thợ may | thợ may |
| Làm vườn | làm vườn, thợ may |
| Magnus | Magnus, làm vườn, thợ may |
| Thủy thủ | Magnus, thủy thủ, làm vườn, thợ may |
| Thợ bánh | Magnus, thợ bánh, thủy thủ, làm vườn, thợ may |

Vì sao cách này được? Người mới đến đã thắng người đứng ngay sau mình. Còn người đứng ngay trước thì người mới đã đi qua, tức là chưa thắng, mà không có hòa thì chưa thắng nghĩa là đã thua. Những người khác không đổi người đứng cạnh. Vậy sau mỗi lần thêm người, hàng vẫn đúng, với bao nhiêu người và kết quả nào cũng thế.

![Hình 5. Tấm ảnh. Ai cũng đã thắng người đứng ngay sau mình. Người cuối hàng đã thắng người đầu hàng.](figs/05-vi.svg)

Hàng người này không xếp từ giỏi nhất đến kém nhất. Ông thợ may đứng tận cuối hàng, mà chỉ riêng ông đã thắng người đứng đầu.

## Khi nào thì đếm số trận thắng

Cách này dùng được khi hai vật nào trong nhóm cũng được so với nhau đúng một lần, và lần so nào cũng có bên thắng. Nếu lại phải tìm một vật đứng vững trước tất cả, hãy chọn vật thắng nhiều lần nhất, rồi hỏi nếu nó không được thì sao. Chính con số lớn nhất gánh cả lý luận.

Nhưng cách này không nói ai giỏi nhất. Cho năm người đứng thành vòng tròn, mỗi người thắng hai người kế tiếp. Khi đó ai cũng có hai trận thắng, và cả năm đều là vua. Trong 1024 bảng kết quả có 24 bảng mà ai cũng thắng đúng hai trận, và với các bảng ấy, dòng chữ trên cúp chẳng giúp được gì. Còn nếu trận đấu có thể hòa thì lý luận hỏng ngay, vì "chưa thắng" không còn nghĩa là "đã thua".

![Hình 6. Mỗi người đã thắng hai người kế tiếp trên vòng tròn. Ai cũng có hai trận thắng, và cả năm đều là vua.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ mười mẩu giấy đến một chiếc cúp.](figs/07-vi.svg)

Ông thợ ảnh viết mấy dòng sau lưng tấm ảnh.

::: {.verse}
**Cách đứng vào hàng**

| Đi dọc theo hàng người,
|     Gặp ai từng thua mình
| Thì dừng chân mỉm cười,
|     Đứng phía trước, lặng thinh.
|
| Nếu chưa thắng ai cả,
|     Cứ xuống đứng cuối hàng.
| Ông cuối từng quật ngã
|     Người đầu, thật vẻ vang.
:::

Giáo sư cho cả bốn ông vua lần lượt uống. Magnus thắng nhiều trận nhất nên được cầm cái quai. Anh thủy thủ đem cúp đi rửa.

Rồi một bác thợ mộc đến, và các đô vật phải nhường chỗ. Bác sắp dựng một võ đài mới có sáu cái cọc, và muốn chăng dây giữa các cọc. Bác chỉ có một yêu cầu. Không được để ba sợi dây khép thành tam giác, vì ai ngã vào đó thì chui ra trông không được oai. Bác chăng được nhiều nhất bao nhiêu sợi?

## Bí mật toán học

> **Đồ thị thi đấu:** đồ thị mà hai đỉnh nào cũng được nối bằng đúng một mũi tên. Điểm của một đỉnh là số mũi tên đi ra từ đỉnh ấy. Với $n$ đỉnh, tổng các điểm là $\frac{n(n-1)}2$.
>
> **Vua:** đỉnh đến được mỗi đỉnh khác bằng một mũi tên, hoặc bằng hai mũi tên đi nối nhau.
>
> **Định lý:** đỉnh nào có điểm lớn nhất thì đỉnh ấy là vua.
>
> **Lý do:** nếu $K$ không đến được $X$ thì có mũi tên từ $X$ đến $K$ và đến mọi đỉnh mà $K$ đã thắng. Vậy điểm của $X$ lớn hơn.
>
> **Nhiều vua:** nếu không đỉnh nào thắng tất cả các đỉnh khác thì có ít nhất ba vua.
>
> **Một hàng:** trong mọi đồ thị thi đấu, có thể xếp tất cả các đỉnh thành một hàng sao cho mỗi đỉnh có mũi tên đến đỉnh kế tiếp.

Chữ $n$ là số đô vật. Mỗi người trong $n$ người gặp $n-1$ người khác. Cộng lại thì mỗi trận bị tính hai lần, vì thế mới có $\frac{n(n-1)}2$.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Mũi tên | Từ người thắng đến người thua | Vẽ bảng kết quả thành đồ thị |
| Vòng ba người | Magnus, thợ bánh, thợ may | Nhớ rằng "thắng" không truyền qua người khác |
| Điểm lớn nhất | Người cầm cái quai | Tìm một ông vua bằng cách đếm |
| Hơn một trận thắng | $X$ đứng trên $K$ và mọi người thua $K$ | Hiểu vì sao điểm lớn nhất là đủ |
| Nhiều vua | Bốn người một chiếc cúp | Không nhầm vua với người giỏi nhất |
| Hàng người | Người mới dừng trước người đầu tiên mình đã thắng | Nối tất cả thành một chuỗi |

## Thử nghĩ xem

1. Anh thủy thủ nói: nếu được thắng thêm một trận với người do anh chọn thì anh cũng là vua. Anh nói đúng không?
2. Một đồ thị thi đấu có bốn đô vật. Cả bốn có thể cùng là vua không?
3. Ông thợ ảnh gọi bác thợ bánh trước, rồi gọi những người kia theo thứ tự tùy ý. Hàng người cuối cùng có nhất thiết giống như cũ không?

::: {.answers}
**Lời giải.** 1. Đúng. Nếu thắng thêm Magnus, anh đã thắng bác làm vườn và Magnus. Qua bác làm vườn, anh vẫn đến được thợ bánh và thợ may như trước. 2. Không. Có sáu trận, nên tổng các điểm là 6. Nếu có người thắng cả ba người kia thì chỉ người ấy là vua. Nếu không, các điểm là 2, 2, 1, 1 hoặc 2, 2, 2, 0, mà người có 0 trận thắng thì không phải là vua. Trong trường hợp thứ nhất, gọi hai người có hai trận thắng là $A$ và $B$, trong đó $A$ đã thắng $B$. Khi đó $A$ thắng thêm một người $C$ và thua $D$, còn $B$ thắng $C$ và $D$. Vậy $D$ chỉ thắng $A$, và $C$ chỉ thắng $D$. Từ $C$ ta đến được $D$ và $A$, nhưng không đến được $B$. 3. Không. Nếu gọi theo thứ tự thợ bánh, thợ may, thủy thủ, làm vườn, Magnus thì cuối cùng được hàng Magnus, làm vườn, thợ bánh, thợ may, thủy thủ. Cùng một bảng kết quả có thể có nhiều hàng đúng. Lý luận ở trên chỉ hứa rằng có một hàng.
:::

## Ghi chú lịch sử

**Vua trong sân gà.** Năm 1953, H. G. Landau viết một bài về quan hệ thống trị và cấu trúc của các xã hội loài vật. Ông chứng minh rằng ai có điểm lớn nhất thì đến được tất cả các con khác sau một hoặc hai bước. Từ "vua" ra đời muộn hơn. Stephen Maurer chọn từ ấy trong một bài báo năm 1980, khi giải thích mô hình này cho các đàn gà. Nhan đề bài báo có nghĩa là "Các định lý về gà vua". Bên cạnh vua ông đặt ra nông nô, là con gà mà con nào cũng đến được sau một hoặc hai bước. Ông còn tìm ra một đàn gà có thể có bao nhiêu vua: số nào từ một đến cả đàn cũng được, trừ việc không bao giờ có đúng hai vua, và đàn bốn con không bao giờ có bốn vua.

*Nguồn: A. El Zein, "About kings and dominating sets in tournaments", Australasian Journal of Combinatorics 91, 2025.*
