---
title: Ai thắng ai?
form: 2
quote: "Mùa này tôi đã có chủ bốn lần, lần nào người ta cũng bảo tôi nặng hơn lần trước."
by: "Chiếc cúp, nói rất khẽ"
---

Chiếc cúp có một cái quai, và năm người đang cùng nắm lấy nó. Suốt tuần họ đã đấu vật, ai cũng gặp mỗi người còn lại đúng một trận. Ở võ đài này không có hòa: đấu đến khi một người nằm ngửa mới thôi. Giờ cả mười trận đã xong, ai cũng biết chắc cúp thuộc về người nào. Chỉ có điều, mỗi người biết chắc một kiểu.

Magnus thắng ba trận, không ai thắng nhiều bằng anh. Anh to như cánh cửa, và đã buông tay ngay từ đầu vì sợ bóp méo cái cúp. Ông thợ may thì bé nhỏ, nhưng ông đã thắng Magnus. Bác thợ bánh đã thắng ông thợ may. Bác làm vườn đã thắng cả bác thợ bánh lẫn ông thợ may. Còn anh thủy thủ đã thắng bác làm vườn. Đó là trận thắng duy nhất của anh, nhưng anh kể lại rất hay.

Trên cúp có dòng chữ cổ: *Dành cho ai đáp lại được mọi người.* Giáo sư Abel đeo kính, đọc dòng chữ nhỏ dưới đế. Đáp lại được một người nghĩa là nói được với người ấy một trong hai câu:

- Tôi đã thắng anh, hoặc
- Tôi đã thắng một người từng thắng anh.

Vậy có hai câu hỏi. Dù kết quả ra sao, có phải lúc nào cũng có một người như thế không? Và làm sao tìm ra người ấy mà không phải xét từng người với từng người?

![Hình 1. Mười mẩu giấy ghi kết quả trong tuần, và chiếc cúp.](figs/01-vi.svg)

Ở nhà bạn có thể chơi một tuần như vậy mà không phải vật nhau. Hãy chấm năm điểm, rồi tung đồng xu cho từng cặp điểm để chọn đầu nào của đoạn nối có mũi tên. Sau đó tìm một điểm đáp lại được bốn điểm kia.

## Cọc và mũi tên

Mười mẩu giấy thì khó nhìn. Alice lập một cái bảng, rồi vẽ thêm một hình: năm cái cọc, giữa hai cọc nào cũng có một sợi dây. Lần này dây phải có chiều. Nó thành mũi tên đi từ người thắng đến người thua.

| Người thắng | đã thắng những ai | Số trận thắng |
|---|---|:-:|
| Magnus | thợ bánh, thủy thủ, làm vườn | 3 |
| Thợ bánh | thủy thủ, thợ may | 2 |
| Làm vườn | thợ bánh, thợ may | 2 |
| Thợ may | Magnus, thủy thủ | 2 |
| Thủy thủ | làm vườn | 1 |

![Hình 2. Bên trái là bảng kết quả, bên phải là mũi tên từ người thắng đến người thua. Hai bên cùng nói mười điều như nhau.](figs/02-vi.svg)

Ở đây nhiều thứ đã bị bỏ đi: trận đấu dài bao lâu, ồn đến đâu, đêm trước ai mất ngủ. Chỉ còn giữ lại ai thắng trong mỗi cặp. Đồ thị mà hai đỉnh nào cũng được nối bằng đúng một mũi tên gọi là **đồ thị thi đấu** (tiếng Anh: *tournament*). Số mũi tên đi ra từ một cọc gọi là **điểm số** của cọc ấy, và ở đây chính là số trận thắng. Trận nào cũng có đúng một người thắng. Vì thế tổng các điểm số luôn bằng số trận, ở đây là $3+2+2+2+1=10=\frac{5\cdot4}2$.

Nhìn vào hình, dòng chữ trên cúp ngắn hẳn lại. Một người đáp lại được mọi người nếu từ người ấy ta đến được mỗi cọc khác bằng một mũi tên, hoặc bằng hai mũi tên đi nối nhau. Người như vậy gọi là **vua** của đồ thị thi đấu. Ông vua này không liên quan gì đến quân vua trong cờ.

## Cứ đi lên mãi thì đi vòng quanh

Oliver có một cách hay để tìm người giỏi nhất. Lấy một người bất kỳ, hỏi xem ai đã thắng người ấy. Người đó hẳn giỏi hơn. Rồi lại hỏi ai đã thắng người đó, và cứ lên như thế cho đến khi không còn ai ở trên.

Nếu có một người thắng cả bốn người kia thì cách này có thể dừng ở người ấy. Nhưng hãy nhìn bảng. Thủy thủ thua Magnus. Magnus thua thợ may. Thợ may thua thợ bánh. Mà thợ bánh lại thua Magnus. Oliver đã đi lên bốn lần, và bây giờ cậu lại đứng trước mặt Magnus.

![Hình 3. Bốn bước của Oliver. Mũi tên vẫn đi từ người thắng đến người thua, nên cậu luôn đi ngược chiều mũi tên. Magnus, thợ may và thợ bánh tạo thành một vòng.](figs/03-vi.svg)

Chỗ hỏng nằm ở chữ "giỏi hơn". Với các con số, số thứ nhất lớn hơn số thứ hai, số thứ hai lớn hơn số thứ ba, thì số thứ nhất lớn hơn số thứ ba. Quan hệ như thế gọi là có tính **bắc cầu**. Còn với các trận đấu thì chẳng ai hứa như vậy. Magnus thắng thợ bánh, thợ bánh thắng thợ may, và thợ may thắng Magnus.

::: {.verse}
**Lời ông thợ may**

| Tôi thua bác thợ bánh mì,
|     Bác làm vườn cũng chẳng vì nể nhau.
| Nhưng anh to nhất, ngờ đâu
|     Bị tôi quật ngã ngửa đầu, lạ chưa.
|
| Hai người kia lại từng thua
|     Chính anh to ấy, mới vừa lòng tôi.
| Cúp đầy tôi uống một hơi,
|     Người tôi bé tí, uống rồi còn thèm.
:::

## Chọn người thắng nhiều nhất

Đi theo mũi tên thì bị vòng quanh. Nhưng điểm số là những con số, mà trong mấy con số thì bao giờ cũng có số lớn nhất. Alice bèn chọn người có nhiều trận thắng nhất. Nếu có vài người cùng nhiều nhất thì chọn một trong số đó. Ở đây là Magnus với ba trận. Anh có đáp lại được mọi người không?

Anh đã thắng ba người. Chỉ còn ông thợ may, người đã thắng anh. Khi nào thì Magnus không đáp lại được ông thợ may? Khi trong ba người thua Magnus không ai từng thắng ông thợ may. Võ đài này không có hòa, nên khi đó ông thợ may đã thắng cả ba người ấy, và thắng cả Magnus. Thế là bốn trận thắng, hơn Magnus một trận. Nhưng không ai thắng nhiều hơn Magnus. Vậy trong ba người ấy phải có người đã thắng ông thợ may. Nhìn bảng thì có đến hai người, thợ bánh và làm vườn.

Lập luận này không dựa vào tên ai, cũng không dựa vào số năm. Gọi $K$ là một người có nhiều trận thắng nhất, và $s$ là số trận ấy. Giả sử $K$ không đáp lại được một người $X$. Khi đó $X$ đã thắng $K$. Và $X$ đã thắng cả $s$ người thua $K$, vì nếu có một người trong số ấy thắng $X$ thì nhờ người đó $K$ đã đáp lại được $X$. Vậy $X$ có ít nhất $s+1$ trận thắng. Điều này trái với cách chọn $K$, nên không có người $X$ nào như thế. **Ai có nhiều trận thắng nhất thì người ấy là vua.**

![Hình 4. Nếu K không đáp lại được X thì X đã thắng mọi người thua K, và thắng cả K. Khi ấy X hơn K một trận thắng.](figs/04-vi.svg)

Thế là trả lời xong cả hai câu hỏi. Lúc nào cũng có một người như vậy, và muốn tìm người ấy, chỉ cần đếm số trận thắng.

## Bốn vua một cúp

Oliver muốn biết có phải chỉ mình Magnus là vua không. Cậu dò bảng xem bốn người còn lại.

| Ai | Tự mình thắng | Nhờ qua người khác | Không đáp lại được |
|---|---|---|---|
| Magnus | thợ bánh, thủy thủ, làm vườn | thợ may (qua thợ bánh) | không ai |
| Thợ may | Magnus, thủy thủ | thợ bánh, làm vườn (qua Magnus) | không ai |
| Thợ bánh | thủy thủ, thợ may | làm vườn (qua thủy thủ), Magnus (qua thợ may) | không ai |
| Làm vườn | thợ bánh, thợ may | thủy thủ, Magnus (qua thợ may) | không ai |
| Thủy thủ | làm vườn | thợ bánh, thợ may (qua làm vườn) | Magnus |

Một chiếc cúp mà có tới bốn ông vua, chỉ anh thủy thủ không phải là vua. Muốn làm vua không nhất thiết phải thắng nhiều nhất: ông thợ may chỉ có hai trận.

Đông như thế là có lý do. Nếu một người đã thắng tất cả thì chỉ mình người ấy là vua, vì không ai đáp lại được người ấy. Ở đây không ai thắng tất cả. Vậy người nào cũng từng thua một người nào đó, và điều này dẫn đến ba ông vua.

1. Lấy một ông vua $K$. Ở võ đài của ta, đó là Magnus.
2. Chỉ nhìn nhóm những người đã thắng $K$ và các trận họ đấu với nhau. Gọi $L$ là người thắng nhiều nhất trong nhóm nhỏ ấy. Theo câu in đậm ở trên, $L$ đáp lại được mọi người trong nhóm. $L$ cũng đã thắng $K$, nên nhờ qua $K$ mà đáp lại được tất cả những người thua $K$. Thế là không sót ai, và $L$ là vua. Ở đây chỉ có ông thợ may từng thắng Magnus, vậy $L$ là ông thợ may.
3. Cũng có người đã thắng $L$. Vậy làm lại bước thứ hai, lần này thay $K$ bằng $L$. Ta được một ông vua $P$ đã thắng $L$. Ông thợ may thua bác thợ bánh và bác làm vườn, mà bác làm vườn đã thắng bác thợ bánh. Vậy $P$ là bác làm vườn.

$P$ có thể chính là $K$ không? Không, vì $P$ đã thắng $L$, còn $K$ thì thua $L$. Vậy có ít nhất ba vua.

![Hình 5. Mỗi ông vua mới được chọn trong nhóm những người đã thắng ông vua trước. Ở đây K là Magnus, L là ông thợ may, P là bác làm vườn.](figs/05-vi.svg)

Một tuần với năm đô vật có mười trận, mỗi trận có hai kết quả. Vậy có $2^{10}=1024$ bảng kết quả khác nhau. Cho máy tính duyệt hết các bảng và đếm số vua thì được:

| Số vua | 1 | 2 | 3 | 4 | 5 |
|---|:-:|:-:|:-:|:-:|:-:|
| Số bảng kết quả | 320 | 0 | 520 | 120 | 64 |

## Tấm ảnh chung

Còn phải chụp một tấm ảnh. Ông thợ ảnh muốn cả năm người đứng thành một hàng dọc, và trừ người cuối ra, ai cũng đứng ngay trước một người mình đã thắng.

Lúc nào cũng xếp được như thế. Ta gọi từng người một. Ai mới đến thì đi từ đầu hàng xuống, và dừng lại ngay trước người đầu tiên mà mình đã thắng. Nếu không gặp ai như vậy thì xuống đứng cuối hàng.

| Ai đến | Hàng người sau đó, từ đầu đến cuối |
|---|---|
| Thợ may | thợ may |
| Làm vườn | làm vườn, thợ may |
| Magnus | Magnus, làm vườn, thợ may |
| Thủy thủ | Magnus, thủy thủ, làm vườn, thợ may |
| Thợ bánh | Magnus, thợ bánh, thủy thủ, làm vườn, thợ may |

Vì sao cách này được? Người mới đến đã thắng người đứng ngay sau mình. Còn người đứng ngay trước thì người mới đã đi qua, tức là chưa thắng, mà không có hòa thì chưa thắng nghĩa là đã thua. Những người khác không đổi người đứng cạnh. Vậy sau mỗi lần thêm người, hàng vẫn đúng, với bao nhiêu người và kết quả nào cũng thế.

![Hình 6. Tấm ảnh. Ai cũng đã thắng người đứng ngay sau mình. Người cuối hàng đã thắng người đầu hàng.](figs/06-vi.svg)

Hàng người này không xếp từ giỏi nhất đến kém nhất. Ông thợ may đứng tận cuối hàng, mà chỉ riêng ông đã thắng người đứng đầu.

## Khi nào thì đếm số trận thắng

Cách này dùng được khi hai đối tượng nào trong nhóm cũng được so với nhau đúng một lần, và lần so nào cũng có bên thắng. Nếu phải tìm một đối tượng đứng vững trước tất cả, hãy chọn bên thắng nhiều lần nhất, rồi xem nếu nó không đứng vững thì sẽ ra sao.

Nhưng cách này không nói ai giỏi nhất. Cho năm người đứng thành vòng tròn, mỗi người thắng hai người kế tiếp. Khi đó ai cũng có hai trận thắng, và cả năm đều là vua. Trong 1024 bảng kết quả có 24 bảng mà ai cũng thắng đúng hai trận, và với các bảng ấy, dòng chữ trên cúp chẳng giúp được gì. Còn nếu trận đấu có thể hòa thì lập luận hỏng ngay, vì "chưa thắng" không còn nghĩa là "đã thua".

![Hình 7. Mỗi người đã thắng hai người kế tiếp trên vòng tròn. Ai cũng có hai trận thắng, và cả năm đều là vua.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ mười mẩu giấy đến một chiếc cúp.](figs/08-vi.svg)

Ông thợ ảnh viết mấy dòng sau lưng tấm ảnh.

::: {.verse}
**Cách đứng vào hàng**

| Đi dọc hàng, gặp người
|     Từng bị ngã vì ta
| Thì dừng chân mỉm cười,
|     Đứng ngay trước người ta.
|
| Nếu chưa ai chịu ngã,
|     Cứ xuống đứng cuối hàng.
| Trước sau đều đẹp cả,
|     Ảnh đâu phải bảng vàng.
:::

Giáo sư cho cả bốn ông vua lần lượt uống. Magnus thắng nhiều trận nhất nên được cầm cái quai. Anh thủy thủ đem cúp đi rửa.

Rồi một bác thợ mộc đến, và các đô vật phải nhường chỗ. Bác sắp dựng một võ đài mới có sáu cái cọc, và muốn chăng dây giữa các cọc. Bác chỉ có một yêu cầu. Không được để ba sợi dây khép thành tam giác, vì ai ngã vào đó thì chui ra trông không được oai. Bác chăng được nhiều nhất bao nhiêu sợi?

## Bí mật toán học

> **Đồ thị thi đấu:** đồ thị mà hai đỉnh nào cũng được nối bằng đúng một mũi tên. Điểm số của một đỉnh là số mũi tên đi ra từ đỉnh ấy. Với $n$ đỉnh, tổng các điểm số là $\frac{n(n-1)}2$.
>
> **Vua:** đỉnh đến được mỗi đỉnh khác bằng một mũi tên, hoặc bằng hai mũi tên đi nối nhau.
>
> **Định lý:** đỉnh nào có điểm số lớn nhất thì đỉnh ấy là vua.
>
> **Lý do:** nếu $K$ không đến được $X$ thì có mũi tên từ $X$ đến $K$ và đến mọi đỉnh mà $K$ đã thắng. Vậy điểm số của $X$ lớn hơn.
>
> **Nhiều vua:** nếu không đỉnh nào thắng tất cả các đỉnh khác thì có ít nhất ba vua: $K$, rồi vua $L$ đã thắng $K$, rồi vua $P$ đã thắng $L$.
>
> **Một hàng:** trong mọi đồ thị thi đấu, có thể xếp tất cả các đỉnh thành một hàng sao cho mỗi đỉnh có mũi tên đến đỉnh kế tiếp.

Chữ $n$ là số đô vật. Mỗi người trong $n$ người gặp $n-1$ người khác. Cộng lại thì mỗi trận bị tính hai lần, vì thế mới có $\frac{n(n-1)}2$.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Mũi tên | Từ người thắng đến người thua | Vẽ bảng kết quả thành đồ thị |
| Vòng ba người | Magnus, thợ bánh, thợ may | Nhớ rằng "thắng" không có tính bắc cầu |
| Điểm số lớn nhất | Người cầm cái quai | Tìm một ông vua bằng cách đếm |
| Hơn một trận thắng | $X$ đứng trên $K$ và mọi người thua $K$ | Hiểu vì sao điểm số lớn nhất là đủ |
| Nhiều vua | Bốn người một chiếc cúp | Không nhầm vua với người giỏi nhất |
| Hàng người | Người mới dừng trước người đầu tiên mình đã thắng | Nối tất cả thành một chuỗi |

## Thử nghĩ xem

1. Anh thủy thủ nói: nếu được thắng thêm một trận với người do anh chọn thì anh cũng là vua. Anh nói đúng không?
2. Một đồ thị thi đấu có bốn đô vật. Cả bốn có thể cùng là vua không?
3. Ông thợ ảnh gọi bác thợ bánh trước, rồi gọi những người kia theo thứ tự tùy ý. Hàng người cuối cùng có nhất thiết giống như cũ không?

::: {.answers}
**Lời giải.** 1. Đúng. Nếu thắng thêm Magnus, anh đã thắng bác làm vườn và Magnus. Qua bác làm vườn, anh vẫn đến được thợ bánh và thợ may như trước. 2. Không. Có sáu trận, nên tổng các điểm số là 6. Nếu có người thắng cả ba người kia thì chỉ người ấy là vua. Nếu không, các điểm số là 2, 2, 1, 1 hoặc 2, 2, 2, 0, mà người có 0 trận thắng thì không phải là vua. Trong trường hợp thứ nhất, gọi hai người có hai trận thắng là $A$ và $B$, trong đó $A$ đã thắng $B$. Khi đó $A$ thắng thêm một người $C$ và thua $D$, còn $B$ thắng $C$ và $D$. Vậy $D$ chỉ thắng $A$, và $C$ chỉ thắng $D$. Từ $C$ ta đến được $D$ và $A$, nhưng không đến được $B$. 3. Không. Nếu gọi theo thứ tự thợ bánh, thợ may, thủy thủ, làm vườn, Magnus thì cuối cùng được hàng Magnus, làm vườn, thợ bánh, thợ may, thủy thủ. Cùng một bảng kết quả có thể có nhiều hàng đúng. Lập luận ở trên chỉ cho biết chắc chắn có một hàng.
:::

## Ghi chú lịch sử

**Vua trong sân gà.** Năm 1953, H. G. Landau viết một bài về quan hệ thống trị và cấu trúc của các xã hội loài vật. Ông chứng minh rằng con nào có điểm số lớn nhất thì đến được tất cả các con khác sau một hoặc hai bước. Từ "vua" ra đời muộn hơn. Stephen Maurer chọn từ ấy trong một bài báo năm 1980, khi giải thích mô hình này cho các đàn gà. Nhan đề bài báo có nghĩa là "Các định lý về gà vua". Ngoài vua, ông còn đặt tên "nông nô" cho con gà mà mọi con khác đều đến được sau một hoặc hai bước. Ông còn tìm ra một đàn gà có thể có bao nhiêu vua: số nào từ một đến cả đàn cũng được, trừ việc không bao giờ có đúng hai vua, và đàn bốn con không bao giờ có bốn vua.

*Nguồn: A. El Zein, "About kings and dominating sets in tournaments", Australasian Journal of Combinatorics 91, 2025.*
