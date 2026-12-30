---
title: Bữa tiệc đổi chỗ của những con số
form: 2
quote: "Họ đổi ghế bao nhiêu lần thì tôi chịu. Chỉ biết là số lẻ, vì tôi đang nằm úp mặt xuống bàn."
by: "Đồng xu giữa bàn ăn"
---

Thiệp mời ghi rằng bảy giờ ăn tối, và không ai được ngồi yên một chỗ. Có ba vị khách và ba cái ghế, khách và ghế đều mang số. Cô bé Alice số 1, cậu Oliver số 2, bác đo đất số 3. Giáo sư Abel nấu sáu món, và trước mỗi món khách phải ngồi lại theo một thứ tự chưa dùng lần nào. Ông muốn biết sáu tích trong cái bảng của mình từ đâu mà ra, và ông tin rằng cứ ăn như thế thì sẽ rõ.

Giữa bàn có một đồng xu. Mặt ngửa sáng, khắc dấu cộng. Mặt sấp tối, khắc dấu trừ. Lúc đầu đồng xu nằm ngửa. Giáo sư chỉ đặt ra một luật: cứ hai người đổi ghế cho nhau thì phải lật đồng xu một lần.

![Hình 1. Món đầu tiên. Ai ngồi ghế nấy, và đồng xu hiện dấu cộng.](figs/01-vi.svg)

## Sáu món ăn

Sáu món là vừa đủ. Ghế 1 có ba người để chọn. Ghế 2 còn hai người, và người cuối cùng ngồi ghế cuối cùng. Vậy có $3\times2\times1=6$ thứ tự. Với $n$ khách thì có $n\times(n-1)\times\dots\times1$ thứ tự, và tích này được viết là $n!$ (đọc là $n$ giai thừa).

Mỗi cách xếp thứ tự các số từ $1$ đến $n$ gọi là một **hoán vị**. Ta lần lượt ghi số của người ngồi ghế 1, ghế 2, ghế 3. Hoán vị $3\ 1\ 2$ nghĩa là bác đo đất ngồi ghế 1, Alice ngồi ghế 2, Oliver ngồi ghế 3.

Lạ nhất là đồng xu. Từ $1\ 2\ 3$ sang $3\ 1\ 2$, có thể chỉ mất hai lần đổi ghế, có thể mất bốn lần, cũng có thể mất rất nhiều lần nếu cả bàn thích đi vòng. Giáo sư quả quyết rằng lần nào đồng xu cũng hiện dấu cộng. Đồng xu như chỉ biết ai đang ngồi đâu, còn mọi người đi vòng thế nào thì quên sạch.

Oliver không tin một đồng xu lại giỏi thế.

::: {.verse}
**Đồng xu bướng bỉnh**

| "Đổi thêm một lượt nữa thôi,
| Ai về ghế nấy mình ngồi như xưa,
| Mà xu vẫn sấp, chịu chưa?"
| Hai người kia bảo: "Cứ đưa ghế nào."
|
| Định ba, thành bốn, lạ sao,
| Chín lần hóa chục, lần nào cũng thêm.
| Khăn rơi, súp nguội, nửa đêm,
| Mèo no bánh ngọt nằm êm dưới bàn.
|
| Cứ khi đúng ghế cả đoàn,
| Đồng xu lại ngửa, chẳng màng ai xoay.
:::

## Vì sao không lừa được đồng xu

Alice lấy ra một cuộn dây. Từ mỗi ghế, cô căng một sợi đến cái ghế mang đúng số của người đang ngồi. Nếu ai cũng ngồi đúng chỗ thì các sợi dây buông song song. Với $3\ 1\ 2$, một sợi cắt ngang hai sợi kia.

![Hình 2. Sáu thứ tự. Hàng trên là khách theo thứ tự đang ngồi, hàng dưới là ghế. Mỗi sợi dây nối một người khách với đúng ghế của mình. Số chỗ cắt chẵn thì được dấu cộng, lẻ thì được dấu trừ.](figs/02-vi.svg)

Hai sợi dây cắt nhau khi và chỉ khi số lớn ngồi trước số nhỏ. Một cặp như thế gọi là một **nghịch thế**. Trong $3\ 1\ 2$ có hai nghịch thế là $3,1$ và $3,2$, ngoài ra không còn cặp nào.

Bây giờ cho hai người ngồi cạnh nhau đổi ghế. Chỉ có thứ tự của riêng cặp ấy là khác đi. Đang ngược thì thành xuôi, đang xuôi thì thành ngược. Vậy số nghịch thế tăng một hoặc giảm một. Số chẵn thành số lẻ, số lẻ thành số chẵn. Đồng xu cũng lật đúng như thế.

Nếu hai người ngồi xa nhau thì sao? Ta chia lần đổi ghế ấy thành nhiều bước nhỏ. Cho người ở ghế 1 và người ở ghế 4 đổi chỗ. Khách số 1 đi sang phải, lần lượt vượt qua ba người. Khách số 4 đi sang trái thì chỉ còn phải vượt qua hai người. Cả thảy là $3+2=5$ lần đổi ghế cạnh nhau, và những người khác lại ngồi đúng chỗ cũ. Với hai ghế cách nhau $k$ bước thì cần $k+(k-1)=2k-1$ lần, bao giờ cũng là số lẻ. Vậy lần đổi chỗ nào, gần hay xa, cũng biến chẵn thành lẻ và lẻ thành chẵn.

![Hình 3. Đổi chỗ hai người cách nhau ba ghế cũng bằng năm lần đổi chỗ hai người ngồi cạnh nhau.](figs/03-vi.svg)

Thế là đồng xu chỉ cho biết số nghịch thế chẵn hay lẻ, mà số ấy chỉ tùy ở chuyện ai đang ngồi đâu. Khi mọi người ngồi đúng chỗ thì không có nghịch thế nào. Dù đi đường nào về thứ tự ấy, đồng xu cũng không thể nằm sấp. Oliver đành chịu, mà dù sao bánh ngọt cũng hết rồi.

| Thứ tự | Những cặp ngồi ngược | Số cặp | Đồng xu |
|:---:|---|:---:|:---:|
| 1 2 3 | không có | 0 | + |
| 1 3 2 | 3 trước 2 | 1 | − |
| 2 1 3 | 2 trước 1 | 1 | − |
| 2 3 1 | 2 trước 1, 3 trước 1 | 2 | + |
| 3 1 2 | 3 trước 1, 3 trước 2 | 2 | + |
| 3 2 1 | 3 trước 2, 3 trước 1, 2 trước 1 | 3 | − |

Dấu mà đồng xu cho biết là **dấu của hoán vị**. Với hoán vị $\sigma$ (chữ xích-ma trong bảng chữ cái Hy Lạp), ta viết dấu ấy là $\operatorname{sgn}\sigma$, bằng $+1$ hoặc $-1$.

## Kho thóc đến ăn tối

Đến món thứ tư, giáo sư đặt một tờ giấy cạnh mấy cái đĩa. Trên đó là kho thóc ở truyện 7.3, ba cạnh viết thành ba hàng:

$$A=\begin{pmatrix}2&1&1\\4&3&3\\2&2&4\end{pmatrix}$$

Cạnh thứ nhất đi $2$ về phía đông, $1$ về phía bắc và $1$ lên cao. Vậy cạnh ấy là tổng của ba cạnh ngắn, mỗi cạnh chỉ theo một chiều. Hai hàng kia cũng thế. Ở truyện 7.2 ta đã thấy định thức tách ra được theo từng cạnh. Tách theo cả ba cạnh, cái kho nghiêng thành $3\times3\times3=27$ cái hộp. Mỗi hộp lấy một số từ mỗi hàng.

Phần lớn những hộp ấy chẳng đựng được gì. Nếu hai hàng cùng chọn một cột thì hộp có hai cạnh song song, và hộp ấy bẹp. Chỉ còn lại những cách chọn ba cột khác nhau. Mà ba hàng chọn ba cột khác nhau thì cũng như ba cái ghế đón ba người khách. Trong $27$ hộp chỉ còn $6$ hộp.

![Hình 4. Tất cả 27 cách chọn một cột cho mỗi hàng. Ở những ô màu xám có cột bị chọn hai lần, và hộp bẹp.](figs/04-vi.svg)

Mỗi hộp trong sáu hộp ấy đứng thẳng, độ lớn bằng tích của ba số đã chọn. Thứ tự $2\ 3\ 1$ lấy số thứ hai ở hàng 1, số thứ ba ở hàng 2, số thứ nhất ở hàng 3, được $1\times3\times2=6$. Ba cạnh của hộp lần lượt chỉ về phía bắc, lên cao và về phía đông. Muốn có thứ tự đông, bắc, cao, ta đổi chỗ cạnh đầu với cạnh cuối, rồi đổi chỗ hai cạnh sau. Mỗi lần đổi chỗ thì định thức đổi dấu, cũng như đồng xu phải lật. Hai lần đổi chỗ cho dấu cộng, vậy hộp này được tính là $+6$.

![Hình 5. Sáu cái hộp của kho thóc. Mỗi hộp lấy một số ở mỗi hàng và mỗi cột.](figs/05-vi.svg)

$$\det A=24+6+8-6-16-12=4$$

Vẫn là bốn xe thóc. Lần này chẳng ai phải đẩy gì.

## Công thức

Với $n$ cạnh cũng làm y như vậy. Ứng với mỗi thứ tự $\sigma$, ta lấy một số ở mỗi hàng, nhân lại, để đồng xu chọn dấu, rồi cộng tất cả. Ta viết $a_{12}$ cho số ở hàng 1, cột 2, và $\sigma(1)$ cho người khách ngồi ghế 1. Thế là cả buổi tối gói gọn trong một dòng:

$$\det A=\sum_{\sigma}\operatorname{sgn}\sigma\; a_{1\sigma(1)}\,a_{2\sigma(2)}\cdots a_{n\sigma(n)}$$

Dấu $\sum$ to tướng nghĩa là cộng theo tất cả $n!$ hoán vị. Với thứ tự $2\ 3\ 1$ thì $\sigma(1)=2$, $\sigma(2)=3$ và $\sigma(3)=1$, nên tích là $a_{12}\,a_{23}\,a_{31}$, chính là $1\times3\times2$ vừa rồi. Đây là **công thức Leibniz**.

Ở truyện 7.2, ba điều luật chỉ chừa chỗ cho nhiều nhất một con số. Nhưng ba điều luật cũng có thể chống nhau, khi ấy chẳng con số nào theo nổi cả ba. Rằng cỡ nào cũng có con số ấy thì lúc đó ta mới hứa suông. Công thức này giữ được lời hứa, vì ta kiểm tra được từng điều luật.

| Điều luật | Vì sao công thức tuân theo |
|---|---|
| Một hàng dài gấp đôi thì kết quả gấp đôi, một hàng là tổng thì các kết quả cộng lại | Mỗi tích chứa đúng một số của hàng ấy |
| Hai hàng trùng nhau thì được 0 | Các tích đi thành từng đôi, bằng nhau mà trái dấu, nên triệt tiêu |
| Hộp đơn vị thì được 1 | Chỉ có thứ tự 1 2 3 không gặp số 0, và tích ấy bằng 1 |

Ở điều thứ hai, vì sao các tích đi thành từng đôi? Giả sử hàng 1 và hàng 2 trùng nhau. Lấy một thứ tự bất kỳ rồi cho người ở ghế 1 và người ở ghế 2 đổi chỗ. Vẫn những con số ấy nhân với nhau, nhưng đồng xu đã lật một lần. Nếu cả hai hàng đều là $(2,1,0)$ và hàng thứ ba kết thúc bằng số $3$ thì hai thứ tự 1 2 3 và 2 1 3 cho $2\times1\times3=6$ và $-1\times2\times3=-6$.

Còn một người khách đang đợi câu trả lời. Bác đo đất xưa nay vẫn ghi các cạnh theo cột, Alice thì ghi theo hàng. Sao hai người lại ra cùng một số? Cứ lộn ngược chùm dây lại. Sợi dây đi từ ghế 1 đến số 2 giờ đi từ 2 về 1, nghĩa là hàng và cột đã đổi vai cho nhau. Nhưng không chỗ cắt nào mất đi, cũng không có thêm chỗ nào, nên tích nào vẫn giữ dấu của tích ấy. Hai thứ tự $2\ 3\ 1$ và $3\ 1\ 2$ đổi vai cho nhau, bốn thứ tự kia giữ nguyên. Cả sáu vẫn có mặt, mỗi thứ tự đúng một lần, nên tổng như cũ. Đông khách hơn thì cũng vậy, vì lộn chùm dây thêm một lần nữa là thứ tự nào lại về thứ tự nấy. Đó là $\det A^{\mathsf T}=\det A$, trong đó $A^{\mathsf T}$ là ma trận chuyển vị ở truyện 3.5, tức là $A$ với các hàng viết lại thành cột.

![Hình 6. Lộn ngược chùm dây của 2 3 1 thì được chùm dây của 3 1 2. Vẫn có hai chỗ cắt.](figs/06-vi.svg)

## Dùng được việc gì, không dùng được việc gì

Nhiều người nhớ sáu tích ấy bằng một cách vẽ. Họ chép thêm hai cột đầu vào phía sau ma trận, rồi kẻ ba đường chéo đi xuống mang dấu cộng và ba đường chéo đi lên mang dấu trừ. Đó là quy tắc Sarrus, và ở cỡ 3 thì quy tắc này đúng. Sang cỡ 4, vẽ đường chéo kiểu ấy chỉ được $8$ tích, trong khi công thức cần $4!=24$. Thiếu thế thì sai hẳn. Hãy lấy cái hộp đơn vị trong không gian bốn chiều rồi đổi chỗ hai cạnh đầu. Định thức là $-1$. Không đường chéo nào đi qua đủ bốn số $1$, nên quy tắc cho kết quả $0$, cứ như cái hộp đã bẹp.

![Hình 7. Bên trái, các đường chéo cho kết quả đúng. Bên phải, không đường chéo nào đi qua cả bốn số 1. Sau vạch chấm là các cột đầu được chép lại.](figs/07-vi.svg)

Đừng ai dùng công thức dài này để tính một định thức lớn. Ở cỡ $20$, thóc đã thành bụi mà tính vẫn chưa xong. Công thức có ích ở chỗ cho ta thấy nhiều điều mà không phải tính. Trong công thức chỉ có nhân, cộng và trừ, nên ma trận toàn số nguyên thì định thức cũng là số nguyên, dù lúc khử có thể gặp phân số. Các phần tử xê dịch đủ ít thì định thức xê dịch ít bao nhiêu cũng được. Nhưng thế nào là đủ ít thì phải coi chừng: sai $0{,}01$ ở một số sẽ bị nhân lên với các số ở những hàng khác, mà các số ấy có thể rất lớn. Và nếu phía dưới đường chéo chính toàn số $0$ thì hàng cuối buộc phải lấy số cuối, hàng ngay phía trên phải lấy số áp cuối, cứ thế lên đến hàng đầu. Chỉ còn lại một tích, vì vậy những bậc thang ở truyện 7.3 mới đọc được ngay.

## Con đường đã đi

![Hình 8. Từ những cái ghế đến công thức.](figs/08-vi.svg)

Đến món thứ sáu, con mèo leo lên ngồi ghế số 2, và không ai biết phải lật đồng xu mấy lần. Alice đọc to tờ thực đơn. Cô đã viết thực đơn ở mặt sau tờ giấy của giáo sư.

::: {.verse}
**Thực đơn**

| Mỗi hàng mời đúng một người,
| Cột nào cũng một khách ngồi mà thôi.
| Ba con số ấy nhân rồi,
| Đếm xem dây cắt mấy nơi trên bàn.
| Chẵn, xu ngửa, cộng đàng hoàng,
| Lẻ, xu nằm sấp, nhẹ nhàng trừ đi.
| Lộn dây, chỗ cắt còn y,
| Cột thay hàng, kết quả thì vẫn nguyên.
| Sáu lần như thế, đừng quên,
| Cộng xong, kho thóc hiện lên bốn xe.
:::

Vậy sáu tích là sáu cách ngồi quanh một cái bàn. Nếu có bốn khách, giáo sư sẽ phải kê bàn to hơn và nấu $24$ món. Ông nhìn vào bếp và không nói gì. Hay là làm từng phần, trước hết chỉ cần định xem ai ngồi ghế 1?

## Bí mật toán học

> **Định nghĩa.** Một hoán vị $\sigma$ của $1,2,\dots,n$ là một bộ số $\sigma(1),\dots,\sigma(n)$ trong đó mỗi số từ $1$ đến $n$ xuất hiện đúng một lần. Một nghịch thế là một cặp vị trí $i<j$ mà $\sigma(i)>\sigma(j)$. Dấu $\operatorname{sgn}\sigma$ bằng $+1$ nếu số nghịch thế chẵn, bằng $-1$ nếu số nghịch thế lẻ.
>
> **Đổi chỗ.** Đổi chỗ hai số bất kỳ trong bộ thì dấu của hoán vị đổi.
>
> **Công thức Leibniz.** Với mọi ma trận $n\times n$, $\displaystyle\det A=\sum_{\sigma}\operatorname{sgn}\sigma\;a_{1\sigma(1)}\cdots a_{n\sigma(n)}$, tổng lấy theo tất cả $n!$ hoán vị. Con số này tuân theo ba điều luật của định thức, và là con số duy nhất tuân theo cả ba.
>
> **Chuyển vị.** Với mọi ma trận vuông, $\det A^{\mathsf T}=\det A$.

Nói bằng lời: $a_{1\sigma(1)}$ là số mà hàng 1 chọn, và số ấy nằm ở cột $\sigma(1)$. Như vậy mỗi tích dùng mỗi hàng một lần, mỗi cột một lần, giống như khách và ghế.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hoán vị | Ba người khách trên ba cái ghế | Liệt kê mọi cách lấy một số ở mỗi hàng, mỗi cột |
| Nghịch thế | Hai sợi dây cắt nhau | Đếm xem có bao nhiêu cặp ngồi ngược |
| Dấu của hoán vị | Đồng xu không nhớ đường đã đi | Chọn dấu cộng hay dấu trừ |
| Công thức Leibniz | 27 cái hộp, trong đó 21 cái bẹp | Biết chắc có định thức, và chứng minh các tính chất |
| Chuyển vị | Chùm dây lộn ngược | Điều gì đúng với hàng thì dùng được cho cột |

## Thử nghĩ xem

1. Bốn người khách ngồi theo thứ tự $2\ 4\ 1\ 3$. Những cặp nào là nghịch thế, và đồng xu hiện dấu gì?
2. Một ma trận có các hàng $(0,5,0)$, $(0,0,2)$ và $(3,0,0)$. Hãy tìm định thức bằng công thức.
3. Oliver bảo trong $24$ thứ tự của bốn người khách có lẽ chỉ mười thứ tự mang dấu cộng. Hãy khéo ghép các thứ tự thành từng đôi để thấy phải là $12$.

::: {.answers}
**Lời giải.** 1. Các nghịch thế là $2,1$; $4,1$ và $4,3$. Có ba cặp, số lẻ, nên đồng xu hiện dấu trừ. 2. Chỉ có thứ tự $2\ 3\ 1$ không gặp số $0$. Thứ tự ấy có hai nghịch thế nên mang dấu cộng, và định thức bằng $5\times2\times3=30$. 3. Ghép mỗi thứ tự với thứ tự có được khi người ở ghế 1 và người ở ghế 2 đổi chỗ. Hai thứ tự trong một đôi trái dấu nhau, và mỗi thứ tự thuộc đúng một đôi. Vậy số dấu cộng bằng số dấu trừ, mỗi loại $12$.
:::

## Ghi chú lịch sử

**Gióng chuông suốt mười tám tiếng.** Người kéo chuông ở nước Anh không chơi thành bài. Họ gióng cả dàn chuông theo một thứ tự, rồi theo một thứ tự khác, và không lặp lại thứ tự nào. Từ lượt này sang lượt sau, mỗi quả chuông chỉ được dời nhiều nhất một vị trí, nên chỉ những quả đứng cạnh nhau đổi chỗ. Với tám quả chuông thì có $8!=40\,320$ thứ tự. Nếu mỗi người kéo một quả, hình như mới chỉ có một lần người ta gióng đủ cả, ở xưởng đúc chuông Loughborough năm 1963. Họ bắt đầu từ sáng sớm, quá nửa đêm mới xong, mất gần mười tám tiếng. Bữa tiệc của giáo sư chỉ có sáu thứ tự mà ai cũng thấy dài.

*Nguồn: B. Polster và M. Ross, "Ringing the changes", Plus Magazine.*

**Trò xếp hình không có lời giải.** Năm 1880, rất nhiều người ở Mỹ và châu Âu mải mê đẩy mười lăm miếng vuông mang số trong một cái hộp có một ô trống. Mỗi lần đẩy là một miếng đổi chỗ với ô trống. Nếu cuối cùng ô trống về chỗ cũ thì ô ấy đã sang trái bao nhiêu lần cũng sang phải bấy nhiêu lần, đi lên bao nhiêu lần cũng đi xuống bấy nhiêu lần. Vậy số lần đổi chỗ là chẵn. Vì vậy không bao giờ tới được một thứ tự có số nghịch thế lẻ. W. W. Johnson chứng minh điều này năm 1879, còn W. E. Story chứng minh rằng thứ tự chẵn nào cũng tới được. Một cái hộp chỉ có 14 và 15 đổi chỗ thì đẩy mãi cũng vô ích, hệt như Oliver với đồng xu.

*Nguồn: E. W. Weisstein, "15 Puzzle", MathWorld.*
