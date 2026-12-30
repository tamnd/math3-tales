---
title: Alice gặp lại ba cỗ máy
form: 2
---

Ba cỗ máy đến muộn mất một tiếng, vì tới cây cầu gỗ thì máy nào cũng dừng lại nhường hai máy kia đi trước. Cuối cùng Oliver phải đẩy cả ba qua cầu một lượt, và chúng cho thế là bất lịch sự. Bây giờ chúng đứng thành hàng giữa đám hoa diên vĩ, trước ngực mỗi máy đeo một tấm thẻ trắng, như người ta vẫn đeo trong những cuộc họp chẳng ai biết ai.

Cô bé Alice quen chúng lắm. Chúng ở trong nhà kho gạch đỏ sau vườn giáo sư Abel. Hồi Chương 13, ba máy hợp sức thì làm thay được bất cứ cỗ máy nào: máy đầu xoay, máy giữa kéo, máy cuối lại xoay. Giáo sư đưa chúng sang đây vì cuốn sổ của bà Margaret. Nhưng cuốn sổ đâu phải cỗ máy. Nó chẳng làm cái gì chuyển động cả. Ba cỗ máy thì làm được gì với một bảng số đầy hoa? Và liệu chúng có tìm ra các hướng ở truyện trước mà không cần lập ma trận $S$ không?

![Hình 1. Ba cỗ máy giữa vườn diên vĩ, mỗi máy một tấm thẻ.](figs/01-vi.svg)

## Ba tấm thẻ

Họ thử với một thứ nhỏ trước. Năm chiếc lá bí, đã định tâm, đi vào dưới dạng bảng $Z$ có năm hàng và hai cột. Ba máy kêu rì rì một lúc. Rồi trên mỗi tấm thẻ hiện ra những con số.

![Hình 2. Bảng đã định tâm của năm chiếc lá là tích của ba tấm thẻ.](figs/02-vi.svg)

| Tấm thẻ | Ký hiệu | Ghi những gì | Với các chiếc lá |
|---|---|---|---|
| Công thức | $W^{\mathsf T}$ | Các phương chính, mỗi hàng một phương | $(0{,}71;\ 0{,}71)$ là cỡ, $(-0{,}71;\ 0{,}71)$ là dáng |
| Độ mạnh | $\Sigma$ | Theo mỗi hướng, các chiếc lá khác nhau nhiều đến đâu | $6$ và $2$ |
| Chỗ đứng | $U$ | Theo mỗi hướng, từng chiếc lá đứng ở đâu, mỗi lá một hàng | Lá 4 có $0{,}47$ và $0{,}71$ |

Ở Chương 13, tấm thẻ đầu mang chữ $V$. Ở đây ta viết $W$, vì các hàng của tấm thẻ chính là các hệ số $\mathbf w_1$ và $\mathbf w_2$ ở truyện trước.

Nhân ba tấm thẻ với nhau thì được lại bảng số. Lấy lá 4 làm ví dụ. Lá này rộng hơn trung bình $1$ xen-ti-mét. Với cỡ lá, ta nhân chỗ đứng với độ mạnh rồi với hệ số; với dáng lá cũng vậy:

$$0{,}47\cdot6\cdot0{,}71+0{,}71\cdot2\cdot(-0{,}71)\approx2-1=1.$$

Lá 4 to, nên rộng thêm $2$ xen-ti-mét. Nhưng lá 4 cũng thon, nên lại hẹp đi $1$ xen-ti-mét.

Vậy ra bảng số cũng là một thứ máy. Cho vào các hệ số để pha, bảng số trả về tọa độ của cả năm chiếc lá. Ở truyện trước, $Z\mathbf w$ đã làm đúng việc ấy, chỉ là khi đó chẳng ai nghĩ đến chuyện gọi bảng số là máy.

## Chúng làm thế nào

Máy đầu chưa từng nghe nói đến ma trận $S$. Máy cầm hai cột của bảng số lên và chỉ hỏi một câu: hai cột này có vuông góc không? Hai cột vuông góc khi nhân chúng với nhau theo từng hàng rồi cộng lại thì được $0$. Với chiều rộng và chiều dài, tổng ấy là $16$. Thế là máy xoay hai trục, như Alice đã xoay thước, cho đến khi tổng bằng $0$.

| Lá | 1 | 2 | 3 | 4 | 5 | Độ dài của cột |
|---|---:|---:|---:|---:|---:|---:|
| Rộng − 4 | −3 | −1 | 0 | 1 | 3 | 4,47 |
| Dài − 5 | −3 | −1 | 0 | 3 | 1 | 4,47 |
| Cột thứ nhất sau khi xoay | −4,24 | −1,41 | 0 | 2,83 | 2,83 | 6 |
| Cột thứ hai sau khi xoay | 0 | 0 | 0 | 1,41 | −1,41 | 2 |

Hai hàng cuối trông quen quen. Đó chính là tọa độ của các chiếc lá theo cỡ và theo dáng.

Máy giữa đo độ dài từng cột mới, tức là căn bậc hai của tổng các bình phương trong cột. Hai độ dài ấy, $6$ và $2$, là các **giá trị kỳ dị**. Máy cuối chia mỗi cột cho độ dài của cột. Phần còn lại chỉ cho biết chỗ đứng. Nếu bảng có hơn hai cột, máy đầu lấy từng đôi một, hết đôi này sang đôi khác, lặp đi lặp lại cho đến khi đôi nào cũng vuông góc.

Cả ba tấm thẻ hợp lại gọi là **phân tích giá trị kỳ dị** của bảng đã định tâm, viết tắt theo tiếng Anh là SVD. Ta viết $Z=U\Sigma W^{\mathsf T}$. Máy đầu nằm ở cuối công thức, vì phải đứng sát bên thứ được cho vào.

## Vì sao hai con đường gặp nhau

Các công thức trên thẻ có đúng là các phương chính không? Ta hãy lập $S$ một lần này thôi, nhưng thay bảng số bằng ba tấm thẻ. Khi đó hai tấm thẻ chỗ đứng gặp nhau ở giữa. Các cột của $U$ dài $1$ và đôi một vuông góc, nên $U^{\mathsf T}U$ là ma trận đơn vị, nhân vào không làm gì cả, và có thể bỏ đi:

$$Z^{\mathsf T}Z=W\Sigma U^{\mathsf T}U\Sigma W^{\mathsf T}=W\Sigma^2W^{\mathsf T}.$$

Xoay, kéo, rồi xoay ngược về như cũ. Dọc theo $\mathbf w_1$, phép này chỉ kéo, và số lần kéo là bình phương của giá trị kỳ dị thứ nhất. Vậy $\mathbf w_1$ là một vector riêng. Muốn từ $Z^{\mathsf T}Z$ sang $S$ thì chia cho $n-1$, ở đây là $4$ vì có năm chiếc lá.

| Hướng | Giá trị kỳ dị | Bình phương | Chia cho 4 | Phương sai ở truyện 14.3 |
|---|---:|---:|---:|---:|
| Cỡ | 6 | 36 | 9 | 9 |
| Dáng | 2 | 4 | 1 | 1 |

Giá trị kỳ dị là một độ dài, không phải phương sai. Muốn biết một hướng giải thích được bao nhiêu thì phải lấy bình phương. Hướng thứ nhất giữ $36$ phần trong $40$ phần, tức là 90 phần trăm. Nếu lấy $6$ phần trong $8$ phần thì ra 75 phần trăm, và nhiều người đã nhầm như thế.

## Cỗ máy đắc ý

Đến lượt hoa diên vĩ, Oliver muốn làm cho nhanh. Cậu chép năm bông hoa thẳng từ trong sổ ra rồi cho vào máy, không trừ trung bình. Máy đầu quay một hồi, huýt còi, rồi chỉ kim về một phía. Theo tấm thẻ thứ hai, riêng hướng này đã giữ 96 phần trăm của tất cả. Oliver chạy đi lấy xẻng, phòng khi ở đó có kho báu.

::: {.verse}
**Cỗ máy đắc ý**

| Cỗ máy quay, rồi hát,
| Rồi chỉ kim thật nhanh:
| "Câu trả lời ở đó!"
| Chỗ ấy, cỏ mọc xanh.
|
| Oliver chạy tới,
| Vạch cỏ tìm khắp nơi.
| Chỉ có một con dế
| Nằm gãi bụng, nghỉ ngơi.
|
| Đó là chỗ chính giữa,
| Ai trong vườn chẳng hay.
| "Trừ trung bình đi đã,"
| Thầy nói, "rồi hãy quay."
|
| Trừ xong, máy nghĩ lại,
| Chỉ dọc theo hàng hoa.
| Theo hướng này mà ngắm,
| Hoa mới đứng cách xa.
:::

Alice đem công thức của máy so với bông hoa trung bình. Bông hoa ấy có các số đo $(5{,}74;\ 3{,}16;\ 3{,}68;\ 1{,}20)$, và tính một mũi tên dài $1$ chỉ về phía đó thì không khó.

| | Đài: dài | Đài: rộng | Cánh: dài | Cánh: rộng |
|---|---:|---:|---:|---:|
| Hướng máy tìm được, bảng chưa định tâm | 0,74 | 0,40 | 0,51 | 0,17 |
| Mũi tên chỉ về bông hoa trung bình | 0,75 | 0,42 | 0,48 | 0,16 |
| Hướng máy tìm được, bảng đã định tâm | 0,28 | −0,04 | 0,88 | 0,39 |

Hai hàng đầu gần như nhau. Máy đã làm việc vất vả để tìm ra rằng đám hoa nằm ở chỗ đám hoa.

![Hình 3. Hai đặc điểm của năm bông diên vĩ. Khi chưa định tâm, mũi tên đi từ gốc tới đám mây. Khi đã định tâm, mũi tên nằm dọc theo đám mây.](figs/03-vi.svg)

Lý do là các máy đo mọi thứ từ gốc tọa độ. Trong bảng chưa định tâm, gốc là một bông hoa có bốn số đo đều bằng $0$. Mọi bông hoa thật đều ở rất xa bông ấy, lại cùng nằm về gần một hướng, nên hướng đó thắng. Vì thế, tỉ lệ lớn chưa chứng tỏ là ta làm đúng. Hãy trừ trung bình trước. Khi đó gốc nằm giữa đám mây, và máy chỉ còn một việc là tìm xem các bông hoa khác nhau thế nào.

## Từng lớp một

Sau đó, năm bông diên vĩ đã định tâm được đưa vào, và các độ mạnh hiện ra là $4{,}83$; $0{,}53$; $0{,}22$ và $0{,}07$. Ứng với mỗi độ mạnh là một cột chỗ đứng và một hàng công thức. Nhân ba thứ ấy với nhau thì được cả một bảng năm hàng, bốn cột, ta gọi là một **lớp**. Cộng cả bốn lớp thì được bảng đã định tâm.

![Hình 4. Bảng đã định tâm của năm bông diên vĩ và các lớp. Màu càng đậm thì số càng xa 0.](figs/04-vi.svg)

Trong lớp thứ nhất, mọi hàng đều cùng một kiểu, chỉ khác là đậm hơn, nhạt hơn, hoặc đổi hết dấu. Vì vậy kể lại lớp này rất ngắn: một công thức, và mỗi bông hoa một con số. Với bông 3, con số ấy là $4{,}83\cdot0{,}25\approx1{,}20$, chính là tọa độ thứ nhất.

Ta thử dựng lại bông 3. Bắt đầu từ bông hoa trung bình, cộng lớp thứ nhất, rồi lớp thứ hai, cứ thế cho hết.

| Bông 3, dựng từ | Đài: dài | Đài: rộng | Cánh: dài | Cánh: rộng |
|---|---:|---:|---:|---:|
| Chỉ có trung bình | 5,74 | 3,16 | 3,68 | 1,20 |
| Thêm 1 lớp | 6,08 | 3,11 | 4,73 | 1,67 |
| Thêm 2 lớp | 6,27 | 3,33 | 4,69 | 1,64 |
| Thêm 3 lớp | 6,30 | 3,31 | 4,68 | 1,64 |
| Thêm cả 4 lớp | 6,30 | 3,30 | 4,70 | 1,60 |

Sau hai lớp, không số nào của bông 3 sai quá nửa mi-li-mét. Tính cả năm bông thì chỗ sai nhiều nhất chừng một mi-li-mét, mà thước của bà Margaret cũng chỉ chính xác đến thế. Vậy có thể bỏ hai độ mạnh nhỏ nhất, và cùng với chúng, bỏ luôn hai con số cuối của mỗi bông hoa.

## Nên đi đường nào

Cả hai con đường cùng dẫn tới những hướng như nhau, vậy cần gì đến máy? Với một nghìn bông hoa của bà Margaret, ma trận $S$ chỉ có bốn hàng, bốn cột, lập một loáng là xong. Nhưng con đường cũ có hai chỗ yếu.

Chỗ yếu thứ nhất là độ chính xác. Giả sử có người đo bốn cọng hoa bằng hai chiếc thước, và hai thước gần như khớp nhau. Hai cột đã định tâm là $(1;\ -1;\ 0{,}0001;\ -0{,}0001)$ và $(1;\ -1;\ -0{,}0001;\ 0{,}0001)$. Lập $Z^{\mathsf T}Z$ thì phải cộng các tích, được $2{,}00000002$ và $1{,}99999998$. Máy tính bỏ túi chỉ giữ tám chữ số sẽ ghi cả hai là $2{,}0000000$. Thế là hai cột trông giống hệt nhau, và chênh lệch nhỏ giữa hai chiếc thước mất hẳn. Còn ba cỗ máy thì xoay các cột của chính bảng số. Xoay xong, chênh lệch nhỏ ấy đứng riêng một cột và đo được. Hai độ mạnh là $2$ và $0{,}0002$, máy tính bỏ túi tám chữ số giữ được cả hai.

Chỗ yếu thứ hai là kích thước. Hãy nghĩ tới một trăm bức ảnh, mỗi bức có $64$ hàng, mỗi hàng $64$ điểm. Mỗi bức ảnh là một vật, mỗi điểm là một đặc điểm, nên bảng số có $100$ hàng và 4096 cột.

![Hình 5. Bảng số của một trăm bức ảnh và ma trận S, vẽ theo cùng tỉ lệ.](figs/05-vi.svg)

Ma trận $S$ có hơn mười sáu triệu ô, gấp khoảng bốn mươi lần bảng số, mà chẳng nói thêm điều gì ngoài những gì bảng số đã nói. Thật ra cũng không có nhiều thứ để tìm. Cộng chênh lệch của cả trăm bức ảnh so với ảnh trung bình thì được $0$, nên biết chín mươi chín bức là suy ra bức cuối cùng. Nhiều nhất chỉ có $99$ độ mạnh khác $0$.

| | Đi qua ma trận $S$ | Đi thẳng từ bảng số |
|---|---|---|
| Nên dùng khi | Nhiều hàng, ít cột | Nhiều cột, hoặc cần cả những chênh lệch nhỏ |
| Chỗ yếu | Bình phương nuốt mất các số nhỏ, và $S$ có thể rất lớn | Tốn công hơn khi bảng quá dài |
| Nhận được gì | Các hướng và phương sai. Muốn có tọa độ phải nhân thêm một lần | Hướng, độ mạnh và chỗ đứng cùng một lúc |
| Vẫn phải làm | Định tâm và chọn đơn vị | Định tâm và chọn đơn vị |

Ba cỗ máy tìm ra đúng những hướng của truyện trước, nên cũng vấp ở đúng những chỗ ấy: vòng tròn, một lần lỡ bút, một chênh lệch nhỏ mà quan trọng. Nếu hai độ mạnh bằng nhau thì hướng của chúng không cố định. Nếu máy đổi dấu cả một hàng công thức thì cũng đổi dấu cột chỗ đứng tương ứng, và tích vẫn như cũ.

## Con đường đã đi

![Hình 6. Từ bảng số đến các tọa độ theo đường tắt.](figs/06-vi.svg)

Trước khi về, ba cỗ máy tặng Alice ba tấm thẻ. Cô ghim chúng lên cửa kho dụng cụ, bên dưới viết thêm mấy câu:

::: {.verse}
**Ba tấm thẻ**

| Thẻ đầu chỉ hướng mà trông,
| Thẻ hai đo khoảng mênh mông thế nào.
| Thẻ ba chỉ chỗ đứng vào
| Của từng bông một, thấp cao rõ ràng.
| Đem nhân ba thẻ theo hàng,
| Vườn hoa trở lại dọc ngang như thường.
| Khỏi nhân bảng với bảng gương,
| Trừ trung bình đã, nhường đường máy đi.
:::

Có tìm được các hướng mà không cần lập $S$ không? Có. Hãy xoay các cột của bảng đã định tâm cho đến khi chúng vuông góc, thế là có đủ hướng, độ mạnh và chỗ đứng. Hai lớp đã gần đủ để dựng lại bông 3. Nhưng Alice còn một điều chưa yên tâm. Ba cỗ máy đi tìm những hướng mà theo đó các bông hoa khác nhau nhiều nhất. Nếu có người đi tìm thứ khác, chẳng hạn một mặt phẳng đi qua thật sát tất cả các bông hoa, thì tấm bản đồ của người ấy có tốt hơn không?

## Bí mật toán học

> Cho $Z=X-\mathbf 1\mathbf m^{\mathsf T}$ là bảng đã định tâm của $n\ge2$ vật với $d$ đặc điểm, có hạng $r$. Khi đó
>
> $$Z=U\Sigma W^{\mathsf T}=\sum_{k=1}^{r}\sigma_k\,\mathbf u_k\mathbf w_k^{\mathsf T},\qquad\sigma_1\ge\dots\ge\sigma_r>0.$$
>
> Các cột $\mathbf u_k$ của $U$ là những vector đơn vị đôi một vuông góc, và các cột $\mathbf w_k$ của $W$ cũng vậy.
>
> **Hướng:** $\mathbf w_k$ là vector riêng của $S=\frac1{n-1}Z^{\mathsf T}Z$, với trị riêng $\lambda_k=\dfrac{\sigma_k^2}{n-1}$.
>
> **Tọa độ:** $T=ZW=U\Sigma$. Hàng $i$ chứa các tọa độ của vật thứ $i$.
>
> **Hạng:** $r\le n-1$ và $r\le d$.

Dòng đầu đọc như sau. Ký hiệu $\mathbf 1$ là một cột toàn số 1, còn $\mathbf 1\mathbf m^{\mathsf T}$ là bảng mà hàng nào cũng là trung bình, nên phép trừ ấy chính là định tâm. Dấu lớn ở giữa bảo ta cộng các lớp từ $k=1$ đến $k=r$, và hạng $r$ là số lớp khác $0$. Một cột nhân với một hàng, $\mathbf u_k\mathbf w_k^{\mathsf T}$, cho ra cả một bảng. Nếu hai số $\sigma_k$ bằng nhau thì có nhiều cách chọn hướng cho chúng.

Vì sao $ZW=U\Sigma$? Hãy nhân $Z=U\Sigma W^{\mathsf T}$ với $W$ về bên phải, rồi dùng $W^{\mathsf T}W=I$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| SVD của bảng đã định tâm | Ba cỗ máy với ba tấm thẻ | Có cùng lúc hướng, độ mạnh và tọa độ |
| Giá trị kỳ dị | Độ dài của một cột đã xoay | Biết các vật khác nhau nhiều đến đâu theo một hướng |
| $\lambda=\sigma^2/(n-1)$ | Độ dài, bình phương lên rồi chia ra | Từ ba cỗ máy suy ra phương sai |
| Định tâm trước | Mũi tên nằm dọc luống hoa, không phải mũi tên chỉ tới luống hoa | Biết các vật khác nhau thế nào, chứ không phải ở đâu |
| Lớp | Một công thức, mỗi hàng đậm nhạt khác nhau | Dựng lại bảng từ ít con số |
| Đường tắt | Một dải mỏng bên cạnh một hình vuông khổng lồ | Giữ chữ số, đỡ tốn chỗ |

## Thử nghĩ xem

1. Một bảng đã định tâm có $11$ hàng, hai cột, và hai giá trị kỳ dị là $10$ và $5$. Phương sai theo hai hướng bằng bao nhiêu? Hướng thứ nhất giải thích được bao nhiêu phần trăm?
2. Có sáu vật, mỗi vật năm mươi đặc điểm. Bảng đã định tâm có nhiều nhất bao nhiêu giá trị kỳ dị khác $0$?
3. Một người bạn khoe rằng hướng thứ nhất của mình giải thích được 99 phần trăm. Mọi hệ số của hướng ấy đều dương, và gần như tỉ lệ với trung bình của các cột. Bạn sẽ hỏi câu gì?

::: {.answers}
**Lời giải.** 1. $100/10=10$ và $25/10=2{,}5$. Tỉ lệ là $10/12{,}5$, tức là 80 phần trăm. 2. Nhiều nhất là năm. Sáu hàng cộng lại bằng $0$, nên biết năm hàng thì suy ra hàng cuối. 3. Hỏi xem bảng số đã định tâm chưa. Tổng của mỗi cột phải bằng $0$. Nếu không phải, có lẽ máy đã tìm ra trung bình chứ không phải các chênh lệch.
:::

## Ghi chú lịch sử

**Mười sáu khuôn mặt.** Năm 1991, Matthew Turk và Alex Pentland ở Viện Công nghệ Massachusetts muốn máy tính nhận ra người quen. Mỗi bức ảnh của họ có 128 hàng, mỗi hàng 128 điểm, nên mỗi khuôn mặt là một vật với $16\,384$ đặc điểm. Một ma trận hiệp phương sai $16\,384$ hàng thì họ không kham nổi. Nhưng họ chỉ có mười sáu khuôn mặt, và họ viết rằng ít ảnh như thế thì chỉ có nhiều nhất mười lăm hướng có ý nghĩa. Vậy chỉ cần giải một ma trận mười sáu hàng. Khi vẽ thành ảnh, các hướng ấy trông cũng giống khuôn mặt, nên hai tác giả gọi chúng là eigenface, tức là "khuôn mặt riêng". Và trước tất cả những việc đó, họ làm điều mà Oliver đã quên: trừ đi khuôn mặt trung bình.

*Nguồn: M. Turk và A. Pentland, "Eigenfaces for Recognition", Journal of Cognitive Neuroscience 3 (1), 1991, trang 71 đến 86.*
