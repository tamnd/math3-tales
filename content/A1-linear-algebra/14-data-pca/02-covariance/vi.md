---
title: Những đặc điểm thường đi cùng nhau
form: 2
---

Hai vị khách cùng đến trễ bữa trà một hôm thì đó là chuyện tình cờ. Nhưng nếu suốt mùa hè, hễ người này trễ là người kia cũng trễ, thì phải có ai đó hỏi xem họ đã ở đâu. Cô bé Alice bắt đầu nghĩ như thế về những bông diên vĩ. Trong sổ của bà Margaret, bông nào cánh dài thì đài cũng dài, bông nào cánh ngắn thì đài cũng ngắn, cứ như hai chiều dài ấy đã hẹn nhau từ trước.

"Diên vĩ thì cháu có hỏi cả ngày chúng cũng chẳng nói," bà Margaret bảo. "Hỏi mấy cây bí ấy. Bí thật thà lắm." Bà là chủ khu vườn, đã tự tay đo từng bông hoa ở đây, nên cây nào đáng tin bà đều biết.

Trong nhà kính có năm cây bí non, gieo lần lượt, cây sau cách cây trước một tuần. Alice chọn ở mỗi cây chiếc lá to nhất, đo một lần theo chiều ngang và một lần từ cuống tới ngọn lá. Nhìn chung, lá nào rộng thì cũng dài. Nhưng "nhìn chung" chưa phải là một con số. Hai số đo đi cùng nhau chặt đến mức nào, và liệu một con số có nói được điều đó không?

## Năm chiếc lá bí

![Hình 1. Năm chiếc lá, vẽ lại từ số đo theo cùng một tỉ lệ.](figs/01-vi.svg)

Oliver ngắm lá 5, thấy bề ngang hơn bề dài. Cậu ngắm sang lá 4, thấy bề dài lại hơn bề ngang. Cậu kết luận rằng chiều rộng và chiều dài đang giận nhau.

Cậu đã so nhầm thứ. Không ai hỏi chiều rộng có *bằng* chiều dài hay không. Điều cần hỏi là một chiếc lá rộng *hơn những lá khác* thì có dài *hơn những lá khác* hay không. Vì vậy, trước hết phải so mỗi số đo với trung bình của chính cột ấy. Chiều rộng trung bình là $4$ xen-ti-mét, chiều dài trung bình là $5$ xen-ti-mét. Trừ đi, ta được hai cột chênh lệch. Bước này gọi là **định tâm**.

| Lá | Rộng | Dài | Rộng − 4 | Dài − 5 | Tích |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | −3 | −3 | 9 |
| 2 | 3 | 4 | −1 | −1 | 1 |
| 3 | 4 | 5 | 0 | 0 | 0 |
| 4 | 5 | 8 | +1 | +3 | 3 |
| 5 | 7 | 6 | +3 | +1 | 3 |
| **Tổng** | | | **0** | **0** | **16** |

Bây giờ lá 5 kể một chuyện khác hẳn. So với cả nhóm, chiếc lá ấy vừa rộng hơn, vừa dài hơn.

## Dấu của tích cho biết hai số đứng về phía nào

Cột cuối của bảng nhân hai chênh lệch với nhau. Lá nào lớn hơn cả hai trung bình thì hai chênh lệch đều dương, nên tích dương. Lá nào nhỏ hơn cả hai trung bình thì âm nhân âm, tích vẫn dương. Tích chỉ âm khi chiếc lá hơn trung bình ở số đo này mà kém trung bình ở số đo kia. Trên hình vẽ, độ lớn của tích là diện tích hình chữ nhật nằm giữa điểm và hai đường trung bình.

![Hình 2. Mỗi chiếc lá tạo với hai đường trung bình một hình chữ nhật, diện tích hình ấy là độ lớn của tích. Lá 3 đúng bằng trung bình nên không có hình nào.](figs/02-vi.svg)

Sao không cộng hai chênh lệch cho nhanh? Vì cộng thì lá 1 được $-6$, lá 5 được $+4$, trong khi cả hai lá đều nói cùng một điều: rộng thì đi với dài.

Tổng các tích là $16$. Chia cho $5-1=4$, ta được $4$. Đó là **hiệp phương sai** của chiều rộng và chiều dài. Ta chia cho số lá bớt đi một, đúng như khi tính phương sai ở truyện 14.1 và cũng vì lý do ấy: hai trung bình được tính từ chính năm chiếc lá này. Sách Toán phổ thông thường chia phương sai cho $n$. Chia cách nào thì dấu vẫn thế, chỉ khác nhau một thừa số chung.

Hiệp phương sai dương nghĩa là hai đặc điểm thường nằm cùng phía so với trung bình. Hiệp phương sai âm nghĩa là chúng thường nằm khác phía.

Nếu đem chiều rộng nhân với chính nó thì mỗi tích là một bình phương, và kết quả là $(9+1+0+1+9)/4=5$. Đó chính là **phương sai** của chiều rộng. Vậy phương sai là hiệp phương sai của một đặc điểm với chính nó. Tính tương tự, chiều dài cũng có phương sai $5$.

## Chiếc lá dưới cuốn từ điển

Oliver tin ngay, và lần này cậu tin quá đà. Lá rộng thì dài, cậu bảo, vậy cứ làm cho lá rộng ra thì lá sẽ dài thêm. Cậu ngắt chiếc lá nhỏ nhất, kẹp dưới cuốn từ điển của bà Margaret, rồi ngồi lên cuốn từ điển đến tận giờ đi ngủ.

Sáng hôm sau, chiếc lá phẳng phiu không chê vào đâu được. Nó thoang thoảng mùi giấy cũ, và vẫn dài đúng $2$ xen-ti-mét.

::: {.verse}
**Chiếc lá trong từ điển**

| "Lá nào rộng cũng dài,
| Vậy thì dễ quá thôi!
| Ép cho chiếc này rộng,
| Mai nó dài gấp đôi."
|
| Cậu kẹp vào từ điển,
| Ngồi lên mấy trăm trang,
| Rồi đi ngủ, mơ thấy
| Quả bí to bằng làng.
|
| Sáng ra, cậu mở sách:
| Lá dẹt như tờ giấy,
| Đo đi rồi đo lại,
| Vẫn hai phân như vậy.
|
| Rộng với dài là bạn,
| Không ai dắt ai đi.
| Ngày tháng nuôi cả hai,
| Từ điển nuôi được gì?
:::

Lá 1 vừa hẹp vừa ngắn vì cây của nó non nhất. Cây càng nhiều tuần tuổi, lá càng rộng, và cũng càng dài. Hiệp phương sai cho biết hai đặc điểm đi cùng nhau, nhưng không bao giờ cho biết vì sao. Có thể đặc điểm này gây ra đặc điểm kia, có thể một nguyên nhân thứ ba gây ra cả hai, cũng có thể chỉ là ngẫu nhiên, nhất là khi mới đo có năm chiếc lá.

## Khi kết quả bằng không

Nếu các tích dương và tích âm bù hết cho nhau, hiệp phương sai bằng $0$. Oliver định bụng hiểu là "hai thứ chẳng liên quan gì đến nhau". Bà Margaret bèn lật cho cậu xem một trang sổ cũ, ghi chuyện năm chậu đậu được tưới những lượng nước khác nhau.

| Số cốc nước mỗi tuần | Cao thêm (cm) | Số cốc − 3 | Cao thêm − 4 | Tích |
|---:|---:|---:|---:|---:|
| 1 | 2 | −2 | −2 | 4 |
| 2 | 5 | −1 | +1 | −1 |
| 3 | 6 | 0 | +2 | 0 |
| 4 | 5 | +1 | +1 | 1 |
| 5 | 2 | +2 | −2 | −4 |
| **Tổng** | | **0** | **0** | **0** |

Hiệp phương sai bằng $0$. Oliver đặt bình tưới xuống, nhẹ cả người. Rồi cậu đọc lại trang sổ: chậu đầu khát khô, chậu cuối úng nước. Đậu lớn được hay không là nhờ nước cả đấy chứ.

![Hình 3. Bốn đám mây và hiệp phương sai của chúng. Hai đám dưới đều có hiệp phương sai 0, nhưng các chậu đậu nằm trên một đường cong.](figs/03-vi.svg)

Tưới đến ba cốc thì càng nhiều nước cây càng lớn. Quá ba cốc thì càng tưới càng hại, và hai nửa ấy bù hết cho nhau. Hiệp phương sai chỉ tìm một xu hướng thẳng, đi lên hoặc đi xuống. Nó bằng $0$ nghĩa là không có xu hướng thẳng nào, còn đường cong thì vẫn có thể có. Vì thế, nên vẽ các điểm ra xem trước khi tin con số.

## Mọi cặp trong một bảng

Mỗi bông diên vĩ trong sổ có bốn số đo, mà bốn đặc điểm thì ghép được sáu cặp. Tính riêng sáu lần thì mất toi một buổi chiều. Nhưng hãy nhìn bảng đã định tâm của năm chiếc lá, và đặt tên cho bảng là $Z$. Chép thêm một bản rồi đặt nằm ngang, để cột biến thành hàng. Bản chép ấy ký hiệu là $Z^{\mathsf T}$, gọi là ma trận chuyển vị của $Z$. Bây giờ đem nhân hai bảng. Như ở Chương 3, nhân ma trận nghĩa là lấy từng hàng bên trái nhân với từng cột bên phải rồi cộng lại, đúng cái việc ta vừa làm bằng tay.

![Hình 4. Một phép nhân tìm ra mọi tổng các tích. Chia cho 4, ta được ma trận hiệp phương sai.](figs/04-vi.svg)

Đem kết quả chia cho $n-1$, ta được **ma trận hiệp phương sai**

$$S=\frac1{n-1}Z^{\mathsf T}Z=\begin{bmatrix}5&4\\4&5\end{bmatrix}.$$

Ở đây $n$ là số chiếc lá. Các phương sai nằm trên **đường chéo chính**, từ góc trên bên trái xuống góc dưới bên phải. Các hiệp phương sai nằm hai bên, mỗi số xuất hiện hai lần, vì rộng với dài hay dài với rộng thì cũng là một. Ma trận có hai nửa soi gương qua đường chéo chính như vậy gọi là **ma trận đối xứng**.

Có bảng ấy trong tay, Alice quay lại với năm bông diên vĩ đầu tiên của cuốn sổ. Bảng định tâm của chúng có năm hàng và bốn cột, nên $S$ có bốn hàng và bốn cột.

![Hình 5. Ma trận hiệp phương sai của năm bông diên vĩ. Các phương sai được in đậm.](figs/05-vi.svg)

Chiều dài cánh hoa và chiều dài đài hoa có hiệp phương sai $1{,}45$, một số dương. Riêng chiều rộng đài hoa thì ngang bướng. Hiệp phương sai của đặc điểm này với ba đặc điểm kia đều âm, nghĩa là trong năm bông này, đài càng rộng thì cánh thường càng ngắn.

## Bảng số trả lời cả những câu chưa ai hỏi

Mỗi chiếc lá có chiều rộng $w$ và chiều dài $l$. Sao phải dừng ở đó? Alice ghép chúng thành hai đặc điểm mới. Tổng $w+l$ lớn khi lá to, nên dùng để đo cỡ lá. Hiệu $w-l$ lớn khi lá bè ngang và nhỏ khi lá thon dài, nên dùng để đo dáng lá.

| Lá | Cỡ $w+l$, đã định tâm | Dáng $w-l$, đã định tâm |
|---|---:|---:|
| 1 | −6 | 0 |
| 2 | −2 | 0 |
| 3 | 0 | 0 |
| 4 | +4 | −2 |
| 5 | +4 | +2 |
| **Phương sai** | **18** | **2** |

Thật ra cô chẳng cần lập bảng. Bình phương của một tổng là $(a+b)^2=a^2+b^2+2ab$. Vì vậy phương sai của cỡ lá bằng phương sai này cộng phương sai kia, cộng thêm hai lần hiệp phương sai: $5+5+2\cdot4=18$. Với dáng lá thì phần cuối đổi dấu: $5+5-2\cdot4=2$. Mọi con số ấy đã nằm sẵn trong $S$.

![Hình 6. Hai cách ghép từ cùng hai đặc điểm. Năm chiếc lá khác nhau nhiều về cỡ và chỉ khác chút ít về dáng.](figs/06-vi.svg)

Ghép cách nào cũng thế. Cứ nhân chiều rộng với một hệ số $a$, chiều dài với một hệ số $b$ rồi cộng lại. Cũng bình phương như trên, ta được phương sai $5a^2+5b^2+2ab\cdot4$, và mọi số cần dùng đều có trong $S$.

Phương sai ấy không bao giờ âm, vì đó là một tổng bình phương chia cho một số dương. Do đó không phải bảng nào cũng dùng được. Ma trận có số $1$ trên đường chéo chính và số $3$ ở hai bên trông rất hiền lành, nhưng hiệu của hai đặc điểm sẽ có phương sai $1+1-2\cdot3=-4$. Không có đám lá nào trên đời cho ra ma trận hiệp phương sai như vậy. Ma trận đối xứng không bao giờ cho kết quả âm gọi là **nửa xác định dương**, và ma trận hiệp phương sai nào cũng có tính chất ấy.

## Một con số chẳng cần xen-ti-mét

Hiệp phương sai bằng $4$ là chặt hay lỏng? Thử ghi chiều rộng bằng mi-li-mét. Mỗi chiều rộng lớn gấp $10$ lần, và hiệp phương sai thành $40$. Lá thì vẫn nguyên đó. Vậy độ lớn của hiệp phương sai phụ thuộc vào chiếc thước, nên tự con số ấy không nói được chặt hay lỏng.

Cách chữa vẫn là cách của truyện 14.1: chia cho hai độ lệch chuẩn, tức căn bậc hai của hai phương sai. Đổi đơn vị thì cả tử và mẫu cùng tăng như nhau, nên đơn vị biến mất. Kết quả gọi là **hệ số tương quan**:

$$r=\frac{4}{\sqrt5\cdot\sqrt5}=0{,}8,\qquad\text{tính bằng mi-li-mét}\qquad r=\frac{40}{\sqrt{500}\cdot\sqrt5}=0{,}8.$$

![Hình 7. Đổi đơn vị làm hình giãn ra và hiệp phương sai thay đổi. Hệ số tương quan vẫn giữ nguyên.](figs/07-vi.svg)

Hệ số tương quan luôn nằm từ $-1$ đến $1$, và hai cách ghép lúc nãy cho biết vì sao. Chia mỗi đặc điểm cho độ lệch chuẩn của chính đặc điểm ấy thì cả hai có phương sai $1$ và hiệp phương sai $r$. Khi đó tổng của chúng có phương sai $2+2r$, hiệu có phương sai $2-2r$. Hai số này không thể âm, nên $r$ không xuống dưới $-1$ và không vượt quá $1$. Nếu $r=1$ thì phương sai của hiệu bằng $0$, và mọi điểm nằm trên một đường thẳng đi lên. Nếu $r=-1$, chúng nằm trên một đường thẳng đi xuống.

| Dùng | Khi nào |
|---|---|
| Hiệp phương sai | Các đặc điểm cùng đơn vị, và ta muốn đặc điểm phân tán nhiều có tiếng nói lớn hơn |
| Hệ số tương quan | Đơn vị khác nhau, hoặc ta chỉ cần biết xu hướng thẳng chặt đến đâu |

Dùng hệ số tương quan cũng phải trả giá như khi chuẩn hóa: đặc điểm gần như không chênh lệch vẫn lên tiếng to bằng đặc điểm chênh lệch rất nhiều. Hệ số ấy cũng không cho biết xu hướng dốc nhiều hay ít. Còn nếu một đặc điểm giống hệt nhau ở mọi vật thì không có hệ số tương quan, vì không chia được cho $0$.

![Hình 8. Ma trận tương quan của năm bông diên vĩ.](figs/08-vi.svg)

Vậy hoa có biết hẹn nhau không? Chiều dài cánh và chiều dài đài có hệ số tương quan $0{,}958$. Đúng như Alice ngờ, chúng đi cùng nhau gần như đều bước. Ai xếp đặt chuyện ấy thì nhìn vào các con số chẳng thể biết. Lề cuốn sổ có một gợi ý: bông 1 và bông 2 thuộc cùng một loài, ba bông còn lại thuộc hai loài khác có hoa lớn hơn. Chiều dài và chiều rộng cánh hoa còn đạt tới $0{,}999$. Biết số này là đoán gần trúng số kia, nên có lẽ khu vườn không cần đến bốn cột.

## Con đường đã đi

![Hình 9. Từ hai cột số đến một con số, rồi đến bảng của mọi cặp. Bước cuối dành cho những đặc điểm khác đơn vị.](figs/09-vi.svg)

Alice chép các quy tắc vào mặt trong bìa cuốn từ điển, chỗ Oliver thế nào cũng nhìn thấy:

::: {.verse}
**Bài vè đi đôi**

| Cùng hơn, tích đứng phía dương,
| Hai bên kém cả, cũng đường ấy thôi.
| Một hơn, một kém, lệch đôi,
| Tích âm chen đến, tổng vơi ít nhiều.
| Tổng bằng không, chớ nói liều:
| Đường cong còn giấu bao điều bấy lâu.
| Đổi đơn vị, chớ lo âu:
| Chia hai độ lệch, trước sau bằng nhau.
:::

Cỡ lá có phương sai $18$, còn dáng lá chỉ có $2$. Có cách ghép tách các chiếc lá ra thật xa, có cách ghép khiến chúng gần như giống hệt nhau. Vậy cách ghép nào tách giỏi nhất? Và làm sao tìm ra mà không phải thử hết mọi cách?

## Bí mật toán học

> Cho $Z$ là ma trận dữ liệu đã định tâm của $n\ge2$ vật với $d$ đặc điểm. Phần tử $z_{ij}$ là đặc điểm $j$ của vật $i$, trừ đi trung bình của đặc điểm ấy.
>
> **Hiệp phương sai của đặc điểm $j$ và đặc điểm $k$:** $s_{jk}=\dfrac1{n-1}\displaystyle\sum_{i=1}^n z_{ij}z_{ik}$. Khi $j=k$, đó là phương sai $s_j^2$.
>
> **Ma trận hiệp phương sai:** $S=\dfrac1{n-1}Z^{\mathsf T}Z$. Nó có $d$ hàng, $d$ cột, và $S^{\mathsf T}=S$.
>
> **Tổ hợp với các hệ số $\mathbf w$:** các số $Z\mathbf w$ có phương sai $\mathbf w^{\mathsf T}S\mathbf w=\dfrac{\lVert Z\mathbf w\rVert^2}{n-1}\ge0$.
>
> **Hệ số tương quan:** $r_{jk}=\dfrac{s_{jk}}{s_js_k}$ khi $s_j\ne0$ và $s_k\ne0$, và $-1\le r_{jk}\le1$.

Dấu $\sum$ có $i=1$ ở dưới và $n$ ở trên đọc là: làm như vậy với từng vật, từ vật thứ nhất đến vật cuối cùng, rồi cộng lại. Hai cặp gạch đứng trong $\lVert Z\mathbf w\rVert$ chỉ độ dài của một bộ số, tức căn bậc hai của tổng các bình phương. Như ở truyện 14.1, trong công thức $\mathbf w$ đứng thẳng thành cột, còn $\mathbf w^{\mathsf T}$ là bộ số ấy đặt nằm ngang. Với cỡ lá thì $\mathbf w=(1;1)$, và $\mathbf w^{\mathsf T}S\mathbf w=5+4+4+5=18$. Công thức phương sai của tổ hợp đúng vì mỗi cột của $Z$ có trung bình bằng $0$, nên $Z\mathbf w$ cũng vậy, và tổng bình phương các số trong đó là $(Z\mathbf w)^{\mathsf T}Z\mathbf w=\mathbf w^{\mathsf T}Z^{\mathsf T}Z\mathbf w$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hiệp phương sai | Hình chữ nhật giữa một điểm và hai đường trung bình | Biết hai đặc điểm có cùng tăng hay không |
| Hiệp phương sai bằng 0 | Chậu đậu thiếu nước và chậu đậu úng nước | Nhớ rằng chỉ thiếu xu hướng thẳng |
| Ma trận hiệp phương sai | Bảng số nhân với bản chép đặt nằm | Giữ mọi cặp ở một chỗ |
| Tổ hợp | Cỡ và dáng của chiếc lá | Tạo đặc điểm mới và biết phương sai của đặc điểm ấy |
| Hệ số tương quan | Hình giãn ra mà vẫn là 0,8 | So sánh những cặp khác đơn vị |
| Chưa phải nguyên nhân | Cây thêm tuổi thì lá vừa rộng vừa dài | Nhắc ta hỏi tiếp vì sao |

## Thử nghĩ xem

1. Trong một giỏ lá to nhỏ khác nhau, lá nào cũng có chiều dài đúng bằng hai lần chiều rộng. Hệ số tương quan của hai chiều là bao nhiêu? Có nói được hiệp phương sai là bao nhiêu không?
2. Thước của bà Margaret bị mòn, nên chiều rộng nào cũng bị ghi dư $0{,}5$ xen-ti-mét. Những số nào trong ma trận hiệp phương sai thay đổi?
3. Giả sử trong một năm, số que kem bán ra mỗi ngày và số người cháy nắng có hệ số tương quan dương và lớn. Điều gì có thể gây ra cả hai? Cấm bán kem thì có bớt người cháy nắng không?

::: {.answers}
**Lời giải.** 1. Hệ số tương quan bằng $1$, vì mọi điểm nằm trên một đường thẳng đi lên. Hiệp phương sai còn tùy các lá to nhỏ khác nhau bao nhiêu và tùy đơn vị, nên chưa thể nói được. 2. Không số nào cả. Từng chiều rộng và chiều rộng trung bình cùng dư một lượng như nhau, nên phần dư mất đi khi ta trừ. 3. Những ngày nắng to có thể gây ra cả hai. Cấm bán kem thì người cháy nắng vẫn chừng ấy, chỉ có niềm vui là bớt đi.
:::

## Ghi chú lịch sử

**Cánh tay và cái đầu.** Năm 1888, Francis Galton viết về những số đo "cùng biến thiên" (co-relation). Ông có số đo của khoảng 350 người đàn ông, lấy tại phòng đo của ông ở South Kensington. Một trong các số đo là khoảng từ khuỷu tay đến đầu ngón giữa, tiếng Anh gọi là cubit. Trước hết ông viết mỗi chênh lệch so với số đứng giữa theo một đơn vị riêng, hợp với từng loại số đo, rồi mới đem so sánh.

| Hai số đo | Con số của Galton |
|---|---:|
| Ngón giữa và cubit | 0,85 |
| Chiều cao và cubit | 0,8 |
| Chiều cao và ngón giữa | 0,7 |
| Dài đầu và rộng đầu | 0,45 |
| Chiều cao và dài đầu | 0,35 |

Ông lấy số đứng giữa, còn ta lấy trung bình, nhưng ý tưởng vẫn là một: bỏ chiếc thước đi trước, rồi mới xem hai số đo đi cùng nhau chặt đến đâu.

*Nguồn: F. Galton, "Co-relations and their Measurement, chiefly from Anthropometric Data", Proceedings of the Royal Society of London, tập 45, 1888.*

**Đơn vị không ai kiểm tra.** Ngày 23 tháng 9 năm 1999, tàu vũ trụ Mars Climate Orbiter tới Sao Hỏa rồi mất tích. Ban điều tra phát hiện một chương trình đã ghi số liệu theo hệ đơn vị Anh, tính lực bằng pound, trong khi chương trình nhận số liệu lại tưởng đó là niu-tơn. Một pound lực bằng $4{,}45$ niu-tơn. Mỗi lần chỉ sai một chút, nhưng chuyến bay dài chín tháng, và khi tới nơi con tàu bay thấp hơn dự định khoảng 170 ki-lô-mét. Con số nào còn phụ thuộc vào chiếc thước thì chỉ dùng được khi mọi người đều biết đó là thước nào.

*Nguồn: Mars Climate Orbiter Mishap Investigation Board, Phase I Report, NASA, ngày 10 tháng 11 năm 1999.*
