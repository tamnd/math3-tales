---
title: Bản đồ tốt nhất của một thế giới nhiều chiều
form: 2
quote: "Trên bản đồ của các vị, chỗ ấy cách có một xen-ti-mét. Tôi đã đi bộ, và lỡ cả bữa trưa."
by: "Con kiến, trên cuộn giấy"
---

Oliver ngồi lên thế giới suốt mười lăm phút, vậy mà lúc cậu đứng dậy, thế giới vẫn tròn. Thế giới này làm bằng cao su màu xanh, là đồ của giáo sư Abel, xì hơi ra thì bỏ được vào túi áo. Oliver được giao đem về một tấm bản đồ của thế giới, mà bản đồ thì ai cũng biết là phải phẳng.

Alice có cách khác. Cô giơ quả bóng ra trước ngọn đèn đọc sách. Cao su mỏng, ánh sáng lọt qua, và trên tường hiện ngay một tấm bản đồ. Tấm này phẳng, làm chẳng tốn chút công nào, chỉ có điều Tây Ban Nha và New Zealand nằm đè lên nhau.

![Hình 1. Ngọn đèn vẽ bản đồ phẳng của một thế giới tròn. Hai nơi ở hai phía đối nhau của quả bóng rơi vào cùng một điểm trên tường.](figs/01-vi.svg)

Ép một vật tròn cho phẳng thì phải mất một cái gì đó. Với hoa cũng chẳng khá hơn mấy. Hoa sống trong không gian bốn chiều, còn tờ giấy chỉ có hai. Ba cỗ máy đã tìm ra những phương mà theo đó các bông hoa khác nhau nhiều nhất. Nhưng tờ giấy đặt theo những phương ấy có phải là tờ làm mất ít nhất không? Muốn biết, trước hết phải nói cho rõ thế nào là mất.

## Tấm bản đồ làm mất cái gì

Ta trở lại với mấy chiếc lá bí. Chúng sống trong mặt phẳng, còn tấm bản đồ của chúng chỉ là một đường thẳng. Mỗi chiếc lá có một chỗ thật và một chỗ trên bản đồ. Hai chỗ ấy càng gần nhau thì bản đồ càng tốt. Phần mất của một chiếc lá là khoảng cách giữa hai chỗ, đem bình phương lên. Phần mất của cả đám mây là tổng các bình phương ấy.

Đầu tiên phải chọn chỗ trên bản đồ cho khéo. Từ lá 4 có nhiều cách đi tới đường thẳng. Đường ngắn nhất là đường vuông góc, vì mọi đường khác đều là cạnh huyền của một tam giác vuông có đường ngắn ấy làm cạnh góc vuông. Vậy chỗ tốt nhất trên bản đồ chính là cái bóng đã cho ta tọa độ. Đi từ điểm tới cái bóng như thế gọi là **phép chiếu vuông góc**. Ngọn đèn lúc nãy cũng làm gần như vậy với quả bóng. Nhưng tia sáng của đèn thì tỏa ra, còn ở đây điểm nào cũng đi thẳng tới bản đồ theo góc vuông.

![Hình 2. Lá 4, bóng của lá trên đường thẳng và tâm đám mây tạo thành một tam giác vuông.](figs/02-vi.svg)

Bây giờ hãy nhìn tam giác. Cạnh huyền đi từ tâm đến chiếc lá. Một cạnh góc vuông nằm dọc đường thẳng, đó là tọa độ của lá. Cạnh góc vuông kia ứng với phần mất. Định lý Pythagoras cho biết ba cạnh liên hệ với nhau ra sao. Với lá 4 thì

$$1^2+3^2=10=8+2.$$

Kẻ đường nào thì số mười của lá 4 vẫn không đổi, đường thẳng chỉ chia số ấy ra làm hai phần.

| Lá | Bình phương khoảng cách tới tâm | Giữ được theo đường 45° | Mất đi |
|---|---:|---:|---:|
| 1 | 18 | 18 | 0 |
| 2 | 2 | 2 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | 10 | 8 | 2 |
| 5 | 10 | 8 | 2 |
| Tổng | 40 | 36 | 4 |

## Hai người, một đường thẳng

Alice muốn tìm đường giữ được nhiều nhất, Oliver muốn tìm đường làm mất ít nhất. Chẳng ai ngờ hai việc ấy lại có thể làm chung. Mỗi người lấy một cây bút chì và một bản vẽ năm chiếc lá, rồi ngồi quay lưng vào nhau trên tấm thảm của giáo sư.

::: {.verse}
**Quay lưng vào nhau**

| Cô lo giữ được cho nhiều,
| Cậu lo mất ít, hai chiều quay lưng.
| Thước đưa, bút kẻ tưng bừng,
| "Đường tôi tốt nhất, xin đừng mất công!"
| Quay ra, hai bản đem chồng:
| Nét đè lên nét, vẫn không hai đường.
| Bốn mươi chia đủ trăm phương,
| Giữ nhiều thì mất phải nhường ít đi.
:::

![Hình 3. Bốn đường thẳng qua tâm của năm chiếc lá. Phần giữ được cộng phần mất đi luôn bằng 40.](figs/03-vi.svg)

Kẻ đường nào thì tổng vẫn là $40$, vì số ấy do các chiếc lá quyết định. Phần thứ nhất đã lớn hết mức thì phần thứ hai phải nhỏ hết mức. Vậy đường trải các điểm ra rộng nhất cũng là đường làm mất ít nhất, và ta đã biết cách tìm: đó là phương chính thứ nhất.

Alice hết băn khoăn, nhưng vẫn còn một điều nên thử. Từ nãy đến giờ đường nào cũng đi qua tâm đám mây. Liệu một đường không qua tâm có tốt hơn không? Oliver dịch đường thẳng sang bên rồi đo lại.

| Khoảng cách từ tâm đến đường thẳng | 0 | 1 | 2 |
|---|---:|---:|---:|
| Tổng phần mất | 4 | 9 | 24 |

Vừa dịch đi đã thấy tệ hơn. Trung bình là điểm mà độ lệch ở hai bên cân bằng nhau. Giả sử một chiếc lá cách đường thẳng $a$, trong đó một phía mang dấu cộng, phía kia mang dấu trừ. Khi đường thẳng dịch đi một đoạn $h$, khoảng cách ấy thành $a-h$, và bình phương là $a^2-2ah+h^2$. Năm số $a$ cộng lại bằng $0$, nên với cả năm chiếc lá, các số hạng $2ah$ bù hết cho nhau, chỉ còn $5h^2$ là phần tăng thêm. Vậy đường tốt nhất phải đi qua trung bình, và đây là thêm một lý do để định tâm.

## Tờ giấy cho những bông hoa

Khi có bốn đặc điểm, bản đồ không nhất thiết là một đường thẳng. Bản đồ có thể là một tờ giấy có hai hướng, hay một không gian có ba hướng. Cả ba đều không cong chỗ nào, nên hình học gọi chung là các **phẳng**. Phẳng có $k$ hướng gọi là **$k$-phẳng**. Tam giác vuông vẫn như cũ, chỉ khác là cạnh nằm trong $k$-phẳng bây giờ gồm nhiều tọa độ. Với bông 3, tọa độ $1{,}20$ và tọa độ $0{,}29$ đều thuộc về tờ giấy.

Tờ giấy nào là tốt nhất? Mỗi phương chính giữ một phần của tổng bình phương, và phần ấy bằng bình phương của độ mạnh, vào khoảng $23{,}376$; $0{,}280$; $0{,}050$ và $0{,}005$. Từ mỗi phần, tờ giấy giữ lại được một tỉ lệ. Tỉ lệ ấy là $1$ nếu phương nằm trong tờ giấy, là $0$ nếu phương vuông góc với tờ giấy, còn không thì nằm ở giữa, vì bóng không bao giờ dài hơn mũi tên. Nhưng tờ giấy có hai hướng thì chỉ có đúng hai suất trọn vẹn để chia: bốn tỉ lệ cộng lại bằng $2$, và cuối truyện này sẽ nói vì sao. Là bạn thì bạn chia thế nào? Hẳn là dành cả hai suất cho hai phần lớn nhất.

Vậy tờ giấy tốt nhất nằm theo hai phương chính đầu tiên. Cũng như thế, $k$-phẳng tốt nhất nằm theo $k$ phương chính đầu tiên. Phần mất là tổng bình phương của các độ mạnh không dùng đến.

| Số phương giữ lại, $k$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Phần mất của năm bông diên vĩ | 23,712 | 0,336 | 0,055 | 0,005 | 0 |
| Khoảng cách điển hình từ bông hoa đến bản đồ, tính bằng cm | 2,18 | 0,26 | 0,11 | 0,03 | 0 |

Khi $k=0$, mọi bông hoa dồn vào một điểm là trung bình. Hàng cuối dễ hiểu hơn hàng bình phương. Hãy chia đều phần mất cho năm bông hoa rồi lấy căn bậc hai, ta sẽ biết một bông hoa nằm cách chỗ của mình trên bản đồ chừng bao xa. Với hai phương thì khoảng một mi-li-mét.

Sao không chọn luôn hai trong bốn số đo cho đơn giản? Cũng được. Cặp tốt nhất là chiều dài và chiều rộng cánh hoa, mất $2{,}24$. Tờ giấy theo hai phương chính chỉ mất $0{,}055$, ít hơn khoảng bốn mươi lần, vì mỗi trục trên tờ này pha cả bốn số đo.

![Hình 4. Phần mất của những tấm bản đồ khác nhau của năm bông diên vĩ. Bản đồ nào cũng có hai trục. Hình vẽ ba trong sáu cặp số đo.](figs/04-vi.svg)

Từ một chỗ trên bản đồ ta còn có thể đi ngược về. Xuất phát từ trung bình, đi theo phương thứ nhất một đoạn bằng tọa độ thứ nhất, rồi theo phương thứ hai một đoạn bằng tọa độ thứ hai. Ta sẽ đến cái bóng của bông hoa, chứ không đến đúng bông hoa. Ở truyện trước, khi dựng lại bông 3 từ hai lớp, chúng ta đã đi đúng con đường này.

Nên giữ bao nhiêu phương? Không quy tắc nào trả lời thay được nếu chưa biết bản đồ dùng làm gì. Để vẽ lên giấy thì lấy hai. Để cất giữ số liệu thì lấy thêm cho đến khi phần mất nhỏ hơn sai số của cây thước. Dù thế nào, hãy ghi bên cạnh bản đồ là đã mất bao nhiêu.

## Hai đường thẳng dễ nhầm

Giáo sư nhớ lại hồi Chương 11, cả ba cũng từng kẻ một đường thẳng tốt nhất qua một đám điểm, gọi là đường hồi quy. Đường ấy làm cho tổng bình phương các sai số đo theo chiều thẳng đứng nhỏ nhất. Hai đường ấy có phải là một không? Alice tính cả hai cho mấy chiếc lá.

![Hình 5. Hai đường thẳng tốt nhất qua cùng những chiếc lá. Một đường đo phần mất theo góc vuông, đường kia đo theo chiều thẳng đứng.](figs/05-vi.svg)

| | Đường theo phương chính | Đường hồi quy |
|---|---|---|
| Với các chiếc lá | dài $=1\cdot$ rộng $+1$ | dài $=0{,}8\cdot$ rộng $+1{,}8$ |
| Tổng bình phương, đo vuông góc | 4 | 4,39 |
| Tổng bình phương, đo thẳng đứng | 8 | 7,2 |
| Câu hỏi | Đám mây nằm dọc theo đâu? | Đã biết chiều rộng, lá dài chừng nào? |
| Chiều rộng và chiều dài | có vai trò như nhau | có vai trò khác nhau |

Thi theo luật của đường nào thì đường ấy thắng. Biết chiều rộng của lá mà muốn đoán chiều dài thì chỉ sai số của chiều dài là đáng kể, nên phải dùng đường hồi quy. Muốn một đường thẳng thay cho cả đám lá thì dùng đường theo phương chính. Còn nếu biết chiều dài mà muốn đoán chiều rộng thì lại ra đường thứ ba, cứ rộng thêm $1$ thì dài thêm $1{,}25$. Đường theo phương chính nằm giữa hai đường kia.

## Những thứ không chịu nằm phẳng

Quả bóng của Oliver lại được đặt lên bàn. Tâm quả bóng nằm bên trong lớp cao su, nơi chẳng có ai ở. Nếu các địa điểm rải đều trên mặt bóng thì mỗi hướng giữ một phần ba độ phân tán, nên tờ giấy nào qua tâm cũng giữ được hai phần ba và làm mất một phần ba. Không tờ nào hơn tờ nào. Mà thứ bị mất ở đây không phải là một sai số nhỏ. Đó là quãng đường từ Tây Ban Nha sang New Zealand.

Một tờ giấy cuộn tròn còn đáng ngại hơn, vì trông rất hiền lành.

![Hình 6. Một cuộn giấy nhìn từ đầu cuộn. Hai dấu đen cách nhau 1 xen-ti-mét nếu bay thẳng, nhưng cách nhau 16,5 xen-ti-mét nếu bò theo giấy.](figs/06-vi.svg)

Một con kiến bò trên giấy sẽ bảo hai dấu ấy ở xa nhau lắm. Tấm bản đồ chỉ biết khoảng cách đường chim bay, nên đặt chúng sát cạnh nhau. Cuộn giấy thật ra chỉ có một hướng, là hướng dọc theo giấy, nhưng hướng ấy uốn cong, còn phép chiếu thì chỉ biết những thứ phẳng. Có những phương pháp biết trải các đám mây như thế ra. Chúng chỉ hỏi mỗi điểm về những điểm ở ngay cạnh, như con kiến vẫn làm.

Vì vậy, trước khi tin một tấm bản đồ, hãy hỏi ba câu. Đám mây có gần phẳng không, nghĩa là các độ mạnh bị bỏ đi có nhỏ không? Có điểm nào nằm xa hẳn các điểm khác, đến nỗi bình phương khoảng cách ấy kéo cả tờ giấy về phía điểm đó không? Các đặc điểm có đơn vị sao cho bình phương của chúng so sánh được với nhau không? Nếu có một câu trả lời đáng ngờ thì tờ giấy tìm được vẫn là tờ tốt nhất, nhưng có thể vẫn là một tấm bản đồ kém.

## Con đường đã đi

![Hình 7. Cách làm tấm bản đồ phẳng tốt nhất, và cách biết bản đồ đã làm mất bao nhiêu.](figs/07-vi.svg)

Giáo sư xì hơi thế giới rồi gấp lại. Alice viết lên chiếc phong bì đựng quả bóng:

::: {.verse}
**Cách đặt tờ giấy**

| Tìm điểm giữa đám mây,
| Trải giấy đi qua đó.
| Xoay cho mọi bông hoa
| Đứng sát tờ giấy nhỏ.
|
| Bóng trên giấy thì giữ,
| Đoạn vuông góc đành thôi.
| Giữ được nhiều hơn cả
| Là mất ít nhất rồi.
|
| Nhưng trái đất tròn vo,
| Cuộn giấy thì quanh co.
| Trang phẳng dù xoay khéo
| Vẫn có chỗ sai to.
:::

Tờ giấy trải các bông hoa ra rộng nhất có phải cũng là tờ làm mất ít nhất không? Trong các tờ giấy đi qua trung bình thì đúng là thế, vì với chúng hai phần có tổng không đổi. Tờ nào không qua trung bình thì chỉ mất nhiều hơn. Năm bông diên vĩ nằm rất sát tờ giấy của mình. Nhưng trong vườn bà Margaret có ba loài hoa, và bên mỗi bông hoa cắm một chiếc nhãn ghi tên. Nếu cất hết nhãn đi, chỉ dùng các con số mà vẽ bản đồ, liệu bông hoa nào cũng tự tìm về được với loài của mình không?

## Bí mật toán học

> Cho $Z$ là bảng đã định tâm với các hàng $\mathbf z_1^{\mathsf T},\dots,\mathbf z_n^{\mathsf T}$ và các giá trị kỳ dị $\sigma_1\ge\sigma_2\ge\dots\ge0$. Gọi $W_k$ là ma trận có các cột là $k$ phương chính đầu tiên, và $Q$ là một ma trận bất kỳ có $k$ cột đơn vị, đôi một vuông góc. Khi đó
>
> $$\lVert\mathbf z_i\rVert^2=\lVert Q^{\mathsf T}\mathbf z_i\rVert^2+\lVert\mathbf z_i-QQ^{\mathsf T}\mathbf z_i\rVert^2.$$
>
> **Hai mục tiêu là một:** tổng các số hạng thứ nhất ở vế phải lớn nhất khi và chỉ khi tổng các số hạng thứ hai nhỏ nhất.
>
> **$k$-phẳng tốt nhất:** $Q=W_k$ cho phần mất nhỏ nhất, và phần mất ấy bằng $\sigma_{k+1}^2+\sigma_{k+2}^2+\cdots=(n-1)(\lambda_{k+1}+\lambda_{k+2}+\cdots)$.
>
> **$k$-phẳng bị dịch đi:** trong mọi $k$-phẳng, kể cả những $k$-phẳng không đi qua trung bình, không có $k$-phẳng nào làm mất ít hơn.
>
> **Đường về:** $\hat{\mathbf x}_i=\mathbf m+W_k W_k^{\mathsf T}\mathbf z_i$ là điểm gần $\mathbf x_i$ nhất trên $k$-phẳng tốt nhất.

Hãy đọc công thức đầu như định lý Pythagoras trong không gian nhiều chiều. Hai cặp vạch đứng là độ dài của mũi tên. $Q^{\mathsf T}\mathbf z_i$ là bộ $k$ tọa độ, thứ ta ghi được lên giấy, còn $QQ^{\mathsf T}\mathbf z_i$ là cái bóng trong không gian lớn. Dấu mũ trên $\hat{\mathbf x}_i$ nhắc rằng đây là bản sao, không phải chính vật ấy. Nếu $\sigma_k=\sigma_{k+1}$, như với quả bóng, thì có nhiều $k$-phẳng cùng tốt nhất.

Vì sao $W_k$ tốt nhất? Phần giữ được của một $Q$ bất kỳ là $\sigma_1^2c_1+\sigma_2^2c_2+\cdots$, trong đó $c_j$ là bình phương độ dài cái bóng của mũi tên đơn vị $\mathbf w_j$ trên $k$-phẳng. Bóng không bao giờ dài hơn mũi tên, nên mỗi số $c_j$ nằm từ $0$ đến $1$. Bây giờ cộng các số ấy theo mọi phương chính. Mỗi cột của $Q$ là một mũi tên dài $1$, nên theo định lý Pythagoras, bình phương các bóng của cột ấy trên mọi phương chính cộng lại bằng $1$. Có $k$ cột, nên các số $c_j$ cộng lại bằng $k$. Muốn tổng lớn nhất thì phải dành trọn số $1$ cho $k$ bình phương lớn nhất.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phép chiếu vuông góc | Chân của đường ngắn nhất tới tờ giấy | Tìm chỗ tốt nhất trên bản đồ |
| Giữ được và mất đi | Hai cạnh góc vuông của một tam giác | Hiểu vì sao hai mục tiêu có chung một đáp án |
| $k$-phẳng tốt nhất | Tờ giấy qua tâm, đặt theo phía rộng nhất | Vẽ bản đồ bằng ít con số |
| Đường về | Từ tâm, đi hai đoạn dọc theo tờ giấy | Dựng lại bông hoa từ bản đồ |
| Đường theo phương chính và đường hồi quy | Những đoạn vuông góc, và những đoạn thẳng đứng | Chọn đường hợp với câu hỏi |
| Đám mây cong | Hai dấu trên một cuộn giấy | Biết khi nào không bản đồ phẳng nào tốt |

## Thử nghĩ xem

1. Một điểm đã định tâm là $(3;\ 4)$. Tọa độ của điểm ấy trên một đường thẳng qua tâm là $4$. Phần mất bằng bao nhiêu?
2. Một đám mây có các giá trị kỳ dị $6$; $3$; $2$ và $0$. Với $k=1$, $k=2$, $k=3$ thì mất bao nhiêu? Bản đồ ba chiều có chính xác hoàn toàn không?
3. Bạn biết chiều cao của một em bé và muốn đoán chiều dài cánh tay. Nên dùng đường nào trong hai đường thẳng tốt nhất? Vì sao?

::: {.answers}
**Lời giải.** 1. Cả thảy có $9+16=25$, giữ được $16$, nên mất $9$. 2. Với $k=1$ mất $9+4+0=13$, với $k=2$ mất $4$, với $k=3$ mất $0$. Bản đồ ba chiều hoàn toàn chính xác, vì đám mây nằm trong một $3$-phẳng. 3. Đường hồi quy. Chiều cao đã biết, nên chỉ sai số của chiều dài cánh tay là đáng kể.
:::

## Ghi chú lịch sử

**Những mặt phẳng nằm sát nhất.** Năm 1901, Karl Pearson công bố bài báo về các đường thẳng và mặt phẳng nằm sát nhất với một hệ điểm trong không gian. Ông mở đầu bằng một rắc rối mà ta đã gặp. Theo cách thông thường, đoán chiều dài chân từ chiều cao thì ra một đường thẳng, mà đoán chiều cao từ chiều dài chân thì ra một đường khác. Ông muốn tìm đường thẳng hay mặt phẳng nằm gần chính các điểm nhất. Vì vậy ông cộng bình phương các khoảng cách vuông góc rồi làm cho tổng ấy nhỏ nhất. Ông cũng viết rằng chữ "khớp nhất" thật ra là do ta quy ước: phải nói rõ cái gì cần nhỏ nhất.

*Nguồn: K. Pearson, "On Lines and Planes of Closest Fit to Systems of Points in Space", Philosophical Magazine, loạt 6, tập 2, 1901, trang 559 đến 572.*

**Bản đồ châu Âu mà không cần bản đồ.** Năm 2008, John Novembre và các đồng nghiệp xem xét 1387 người châu Âu. Với mỗi người, họ có dữ liệu ở gần hai trăm nghìn vị trí trong bộ gene. Đó là một bảng có 1387 hàng và $197\,146$ cột. Họ vẽ tọa độ theo hai phương chính đầu tiên rồi xoay hình đi một chút. Hình ấy trông giống bản đồ châu Âu. Người cùng vùng đứng gần nhau, và có thể nhận ra bán đảo có Tây Ban Nha và Bồ Đào Nha, nhận ra cả nước Ý. Không ai cho phương pháp này biết gì về các nước. Hai phương đã giữ lại được một điều mà rất nhiều đặc điểm cùng có chung.

*Nguồn: J. Novembre và các tác giả khác, "Genes mirror geography within Europe", Nature 456, 2008, trang 98 đến 101.*
