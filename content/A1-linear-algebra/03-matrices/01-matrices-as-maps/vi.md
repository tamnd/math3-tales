---
title: Cỗ máy có bốn con số
form: 2
quote: "Ngôi nhà lúc thì nghiêng, lúc thì phình, lúc thì lộn ngược. Tôi ở yên đây. Cũng phải có ai ở yên chứ."
by: "Gốc tọa độ, ở góc ngôi nhà"
---

Cuối vườn nhà giáo sư Abel, khuất sau mấy bụi dâu, có một nhà kho gạch đỏ suốt ngày kêu thình thịch. Đàn sẻ làm tổ trên mái nghe mãi thành quen, cứ thế mà ngủ, chỉ khi nào tiếng thình thịch im bặt chúng mới giật mình bay túa lên. Một buổi sáng nọ nhà kho im bặt. Giáo sư bèn đưa chìa khóa cho cô bé Alice và cậu bé Oliver, nhờ hai bạn ra xem có chuyện gì.

Chẳng có chuyện gì cả. Các cỗ máy chỉ hết giấy mà thôi. Chúng đứng thành một dãy dài, cỗ nào cũng là một cái hộp gỗ, một bên có khe để đút giấy vào, bên kia có khay để hứng giấy ra. Mặt trước hộp có bốn ô cửa sổ nhỏ, hai ô trên, hai ô dưới. Trong mỗi ô hiện một con số, dưới mỗi ô có một núm vặn để đổi số.

Cỗ máy đầu tiên hiện số 2 và số 0 ở hàng trên, số 0 và số 1 ở hàng dưới. Oliver vẽ một ngôi nhà nhỏ lên giấy kẻ ô rồi rụt rè đưa vào khe, như người ta chìa miếng bánh cho một con chó lạ. Máy kêu thình một tiếng. Ngôi nhà rơi ra khay, cao đúng bằng lúc trước nhưng rộng gấp đôi, cửa ra vào giờ thừa chỗ cho một con bò đi qua.

![Hình 1. Cỗ máy đầu tiên. Ngôi nhà giữ nguyên chiều cao và rộng gấp đôi.](figs/01-vi.svg)

Oliver mải ngắm ngôi nhà, còn Alice cứ nhìn mấy ô cửa sổ. Một tờ giấy có nhiều điểm đến mức không ai đếm nổi, vậy mà điểm nào cũng vừa được đưa tới một chỗ mới. Chỉ có bốn con số, làm sao biết đường mà chỉ chỗ cho ngần ấy điểm?

## Chỉ cần hai mũi tên

Ta cho mỗi điểm trên giấy hai con số: điểm ấy lệch sang phải mấy ô, lên trên mấy ô. Góc nhà nơi cả hai số đều bằng 0 gọi là **gốc tọa độ**. Mũi tên vẽ từ gốc đến một điểm cũng được ghi bằng hai số của điểm đó. Chẳng hạn $(3,1)$ là mũi tên đi sang phải 3 ô và đi lên 1 ô.

Giáo sư vặn núm cho cỗ máy thứ hai hiện ra những số mới. Rồi ông đút vào khe đúng hai mũi tên, không thêm gì khác. Đó là hai mũi tên ngắn nhất vẽ được dọc theo dòng kẻ: một mũi tên sang phải một ô, một mũi tên đi lên một ô.

| Đưa vào | Lấy ra |
|---|---|
| Sang phải một ô, $(1,0)$ | $(2,1)$ |
| Đi lên một ô, $(0,1)$ | $(-1,1)$ |

![Hình 2. Hai mũi tên ngắn đi vào. Chỗ chúng dừng lại được ghi sẵn trên cửa sổ, mỗi mũi tên một cột.](figs/02-vi.svg)

Đến đây thì Alice đọc được mấy ô cửa sổ. Đọc từ trên xuống ở cột bên trái, 2 rồi 1, ta có chỗ dừng của mũi tên thứ nhất. Đọc cột bên phải, $-1$ rồi 1, ta có chỗ dừng của mũi tên thứ hai. Vậy bốn con số chính là hai chỗ dừng.

Một bảng số hình chữ nhật như thế gọi là **ma trận**. Người ta ký hiệu ma trận bằng một chữ in hoa và viết các số trong một cặp ngoặc lớn:

$$A=\begin{pmatrix}2&-1\\1&1\end{pmatrix}$$

Ma trận này có hai hàng và hai cột. Mỗi số trong bảng là một **phần tử**, và địa chỉ của phần tử luôn ghi hàng trước, cột sau. Vậy $a_{12}$ là phần tử ở hàng 1, cột 2, tức là $-1$, còn $a_{21}$ là phần tử ở hàng 2, cột 1, tức là $1$.

## Oliver viết thư cho từng điểm

Hai mũi tên thế là xong. Nhưng còn mũi tên $(3,1)$, và bao nhiêu mũi tên khác nữa?

Oliver tin chắc rằng mỗi điểm phải có một tờ lệnh riêng, nên cậu ngồi xuống một chiếc thùng rỗng và bắt đầu viết. Cậu viết từ góc nhà, dọc theo nền nhà rồi lên một bức tường, mỗi lần nhích một phần mười ô. Tới lúc chuông gọi uống trà, cậu đã viết được cho ba mươi mốt điểm, bút chì mòn còn bằng hạt đậu. Vậy mà ở giữa hai điểm bất kỳ của cậu vẫn còn nhiều điểm chưa có lệnh đến mức viết cả đời cũng không hết.

::: {.verse}
**Danh sách của Oliver**

| Viết thư cho điểm chín,
| Rồi lại viết điểm mười.
| Đến chiều, còn bao điểm
| Đứng chờ thư, mỉm cười.
|
| Alice viết hai lá:
| Một cho mũi tên ngang,
| Một cho mũi tên dọc,
| Viết xong, nắng còn vàng.
|
| Điểm nào cũng ghép được
| Từ hai mũi tên này,
| Cứ giữ nguyên công thức
| Là biết chỗ đến ngay.
:::

Alice đã nhận ra điều này: mũi tên $(3,1)$ là ba lần mũi tên ngang cộng với một lần mũi tên dọc. Cô đoán rằng cỗ máy giữ nguyên công thức pha ấy. Thế thì $(3,1)$ phải dừng ở ba lần cột thứ nhất cộng với một lần cột thứ hai:

$$A\begin{pmatrix}3\\1\end{pmatrix}=3\begin{pmatrix}2\\1\end{pmatrix}+1\begin{pmatrix}-1\\1\end{pmatrix}=\begin{pmatrix}5\\4\end{pmatrix}$$

Cô đút mũi tên vào khe xem mình đoán có đúng không. Mũi tên dừng đúng ở $(5,4)$.

![Hình 3. Trước và sau cỗ máy, công thức vẫn là một: ba phần mũi tên thứ nhất, một phần mũi tên thứ hai.](figs/03-vi.svg)

Đó chính là ý nghĩa của phép nhân **ma trận với vector**. (Vector là một mũi tên, hay bộ số của mũi tên ấy.) Các số của vector cho biết phải lấy bao nhiêu phần của mỗi cột. Có một cách tính nhanh hơn mà ai cũng dùng: đi dọc theo một hàng, nhân từng phần tử với số tương ứng của vector rồi cộng lại. Hàng thứ nhất cho $2\cdot3+(-1)\cdot1=5$, hàng thứ hai cho $1\cdot3+1\cdot1=4$. Tính theo hàng thì nhanh tay hơn, còn nghĩ theo cột thì thấy được các mũi tên đi đâu.

## Hai lời hứa

Nhưng tại sao cỗ máy lại giữ nguyên công thức? Giáo sư mở nắp hộp cho hai bạn xem. Bên trong không có bánh răng nào biết ngôi nhà là gì. Chỉ có đúng một công thức: lấy chừng này cột một, lấy chừng kia cột hai, rồi cộng lại.

Từ đó suy ra hai lời hứa. Lời hứa thứ nhất nói về phép cộng mũi tên. Muốn cộng hai mũi tên, ta đặt gốc mũi tên sau vào đầu mũi tên trước. Số ô sang phải cộng với nhau, số ô đi lên cũng cộng với nhau: $(1,1)$ cộng $(2,0)$ là $(3,1)$. Trong bảng dưới đây, một chữ in đậm như $\mathbf x$ thay cho cả một mũi tên.

| Lời hứa | Viết bằng ký hiệu | Vì sao giữ được |
|---|---|---|
| Cộng rồi cho qua máy, hay qua máy rồi mới cộng, kết quả như nhau | $A(\mathbf x+\mathbf y)=A\mathbf x+A\mathbf y$ | Hai công thức pha cộng lại với nhau |
| Kéo giãn gấp bốn rồi cho qua máy, hay qua máy rồi mới kéo giãn, kết quả như nhau | $A(4\mathbf x)=4(A\mathbf x)$ | Mỗi cột lấy gấp bốn thì kết quả cũng gấp bốn |

Ta thử lời hứa thứ nhất với hai mũi tên vừa cộng. Qua máy, $(1,1)$ đến $(1,2)$, còn $(2,0)$ đến $(4,2)$. Cộng hai chỗ dừng lại được $(5,4)$, đúng nơi $(3,1)$ đã dừng.

Lời hứa thứ hai đúng với mọi số chứ không riêng số 4. Phép biến đổi nào giữ được cả hai lời hứa thì gọi là **tuyến tính**. Chiều ngược lại cũng đúng. Giả sử có một cỗ máy khác, ruột gan kỳ quặc đến đâu cũng được, miễn là giữ đủ hai lời hứa. Khi ấy chỉ cần biết hai mũi tên ngắn đi đâu là biết hết mọi mũi tên khác. Vậy có đúng một ma trận mô tả cỗ máy đó.

Trên giấy kẻ ô, ta nhìn thấy được hai lời hứa. Đường thẳng vẫn thẳng, vì đi những bước đều nhau theo một hướng thì qua máy vẫn là những bước đều nhau theo một hướng khác. (Chỉ khi những bước ấy thành 0 thì cả đường thẳng mới co lại còn một điểm. Lát nữa ta sẽ gặp một cỗ máy làm được như thế.) Các dòng kẻ cách đều vẫn cách đều. Ô vuông có thể xiêu đi thành những khung cửa sổ nghiêng, nhưng tất cả nghiêng giống hệt nhau.

![Hình 4. Tờ giấy kẻ ô trước và sau cỗ máy A. Gốc tọa độ đứng yên, mọi ô vuông trở thành những khung cửa nghiêng như nhau. Đường màu xanh chạy theo mũi tên thứ nhất, đường màu cam chạy theo mũi tên thứ hai.](figs/04-vi.svg)

## Những cái núm làm được gì

Cả buổi chiều hôm đó, hai bạn chơi với mấy cái núm. Oliver vặn, Alice ghi số, còn ngôi nhà nhỏ cứ đi vào rồi đi ra, hết lần này đến lần khác mà không than một lời.

| Ma trận | Mũi tên thứ nhất dừng ở | Mũi tên thứ hai dừng ở | Ngôi nhà ra sao |
|---|---|---|---|
| $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | $(0,1)$ | $(1,0)$ | Lật qua đường chéo của ô vuông, ngang và dọc đổi chỗ cho nhau |
| $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | $(1,0)$ | $(1,1)$ | Xiêu sang một bên: chân nhà đứng yên, càng lên cao càng xô sang phải. Đây là **phép trượt** |
| $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | $(0,1)$ | $(-1,0)$ | Quay một phần tư vòng, ngược chiều kim đồng hồ |
| $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ | $(1,0)$ | $(0,0)$ | Bẹp dí, chỉ còn cái bóng nằm trên mặt đất |

![Hình 5. Cùng một ngôi nhà đi qua bốn cỗ máy. Dấu chấm là gốc tọa độ.](figs/05-vi.svg)

Bảng này còn dạy ta cách đặt làm một cỗ máy. Đừng nghĩ đến ngôi nhà. Hãy hỏi hai mũi tên ngắn phải dừng ở đâu, rồi viết hai chỗ dừng thành hai cột. Chẳng hạn ta muốn quay 30 độ. Mũi tên thứ nhất dài 1 ô, nên đầu mũi tên vẫn nằm trên đường tròn bán kính 1 quanh gốc. Vẽ ra rồi đo, ta thấy đầu mũi tên lệch sang phải 0,87 ô và lên trên 0,5 ô. Đó là cột thứ nhất. Mũi tên thứ hai lúc nào cũng đi trước mũi tên thứ nhất một phần tư vòng. Theo cỗ máy ở hàng thứ ba của bảng, quay một phần tư vòng thì $(2,1)$ đến $(-1,2)$, và điểm $(x,y)$ nào cũng đến $(-y,x)$. Vậy mũi tên thứ hai dừng ở $(-0{,}5;\,0{,}87)$, và đó là cột thứ hai.

Số 0,87 gọi là cosin của góc 30 độ, còn 0,5 là sin. Hai số ấy cho biết đầu mũi tên lệch sang phải bao nhiêu, lên trên bao nhiêu. Khi chưa chọn góc nào, người ta viết chữ Hy Lạp $\theta$, đọc là tê-ta, và cỗ máy quay một góc $\theta$ là

$$R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$$

![Hình 6. Phép quay 30 độ. Đầu mũi tên thứ nhất lệch sang phải 0,87 ô, lên trên 0,5 ô, và đó là cột thứ nhất.](figs/06-vi.svg)

## Ngôi nhà không chịu dời chỗ

Rồi Oliver muốn một điều rất đỗi khiêm tốn. Ngôi nhà không cần nghiêng, cũng không cần quay, chỉ cần dời sang phải một ô. Cậu vặn núm đến rát cả ngón tay cái. Ngôi nhà phình ra, đổ xuống, chổng ngược lên trời, nhưng góc nhà bên trái vẫn ở nguyên chỗ cũ, như bị ai đóng đinh.

![Hình 7. Điều Oliver muốn và điều cậu nhận được. Với ngôi nhà màu xanh, cửa sổ hiện 1,5 và 0 ở hàng trên, 1 và 1 ở hàng dưới.](figs/07-vi.svg)

Cái đinh nằm ngay trong công thức. Gốc tọa độ là điểm $(0,0)$, nghĩa là không lấy phần nào của cột một và cũng không lấy phần nào của cột hai. Hai cột có là gì đi nữa, không lấy gì cả thì vẫn được $(0,0)$. Vậy ma trận chẳng bao giờ dời được gốc, và một phép tịnh tiến, tức là dời cả hình đi mà không xoay không nghiêng, không thể là việc của ma trận. Uốn cong cũng thế. Cỗ máy nào biến bức tường thẳng thành bức tường tròn thì đã thất hứa rồi, vặn số nào vào cửa sổ cũng không ra.

(Người vẽ bằng máy tính vẫn dùng ma trận để dời hình. Họ cho mỗi điểm thêm một số thứ ba, lúc nào cũng bằng 1. Khi đó cột thứ ba luôn được lấy đúng một lần, và quãng đường cần dời nằm ở cột ấy. Với ba hàng 1, 0, 1 rồi 0, 1, 0 rồi 0, 0, 1, điểm $(1,2,1)$ đến $(2,2,1)$, tức là sang phải một ô.)

## Ông Edmund mang cân đến

Ông Edmund bán trà, đường và bột mì trong làng, món gì cũng phải cân hai lần mới yên tâm. Hôm ấy ông đến vì một chuyện khác. Một trăm đơn hàng của ông đều dùng chung mấy chiếc cân ấy, chung một bảng giá ấy. Liệu có nhét được cả cân lẫn bảng giá vào một cái hộp không?

Giáo sư kéo từ góc kho ra một cỗ máy có hai hàng cửa sổ và ba cột. Ông Edmund đọc, hai bạn vặn số.

| | Một hộp trà | Một túi đường | Một bao bột |
|---|---:|---:|---:|
| Nặng bao nhiêu ki-lô-gam | 1 | 2 | 5 |
| Giá bao nhiêu đồng xu | 4 | 3 | 2 |

Đơn hàng gồm 2 hộp trà, 1 túi đường và 1 bao bột là vector $(2,1,1)$. Đi vào khe có ba con số, ra tới khay còn hai:

$$\begin{pmatrix}1&2&5\\4&3&2\end{pmatrix}\begin{pmatrix}2\\1\\1\end{pmatrix}=\begin{pmatrix}9\\13\end{pmatrix}$$

![Hình 8. Đưa vào một đơn hàng, lấy ra khối lượng và giá tiền. Mỗi cột thuộc về một mặt hàng.](figs/08-vi.svg)

Chín ki-lô-gam, mười ba đồng xu. Ông Edmund cân gói hàng hai lần, đúng thế thật. Ở cửa hàng, hai lời hứa kia chỉ là lẽ thường: gộp hai đơn thì khối lượng cộng lại, mua gấp bốn thì trả tiền gấp bốn. (Nếu ông Edmund giảm giá cho đơn hàng lớn thì lời hứa thứ hai hỏng ngay, và cỗ máy này chỉ còn nước đem bỏ.)

Ma trận có $m$ hàng và $n$ cột gọi là ma trận $m\times n$. Ma trận ấy nhận vào một vector có $n$ số, mỗi cột một số, và trả ra một vector có $m$ số, mỗi hàng một số. Đơn hàng chỉ có hai số thì không đưa vào máy của ông Edmund được, vì chưa ai nói phải lấy bao nhiêu bột.

## Con đường đã đi

![Hình 9. Từ hai mũi tên đến cỗ máy cho mọi phép biến đổi tuyến tính.](figs/09-vi.svg)

Vậy là câu hỏi của Alice đã có lời đáp. Bốn con số chỉ chỗ được cho mọi điểm, vì điểm nào cũng ghép từ hai mũi tên, và cỗ máy thì giữ nguyên công thức ghép. Chiều hôm ấy, đàn sẻ trên mái nghe vọng lên bài hát này:

::: {.verse}
**Bài hát của nhà kho**

| Mũi tên đi trước một đôi,
| Chỗ dừng thành cột, xong rồi, nghỉ tay.
| Muốn tìm chỗ của điểm này,
| Cứ pha hai cột, đúng ngay như lời.
| Lưới vuông nghiêng ngả, lạ đời,
| Vạch đều qua máy ra rồi đều nhau.
| Đẩy hoài, gốc chẳng đi đâu:
| Chẳng pha gì cả, trước sau đứng ì.
:::

Oliver nhấc ngôi nhà béo từ khay của cỗ máy đầu tiên, thả luôn vào khe của cỗ máy bên cạnh, cỗ máy chuyên quay một phần tư vòng. Nhà kho thình thịch hai tiếng. Hai cỗ máy đứng nối nhau thì có cỗ máy nào một mình làm được việc của cả hai không? Và cỗ nào đứng trước có quan trọng không? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> **Ma trận** $A$ cỡ $m\times n$ là một bảng số $a_{ij}$ hình chữ nhật có $m$ hàng và $n$ cột, trong đó $i$ chỉ hàng, $j$ chỉ cột. Gọi các cột của $A$ là $\mathbf a_1,\dots,\mathbf a_n$.
>
> **Ma trận nhân vector:** $A\mathbf x=x_1\mathbf a_1+x_2\mathbf a_2+\dots+x_n\mathbf a_n$. Số ở hàng $i$ của $A\mathbf x$ là $a_{i1}x_1+a_{i2}x_2+\dots+a_{in}x_n$.
>
> **Tuyến tính:** $A(\mathbf x+\mathbf y)=A\mathbf x+A\mathbf y$ và $A(c\mathbf x)=c(A\mathbf x)$ với mọi số $c$. Do đó $A\mathbf 0=\mathbf 0$.
>
> **Hai mũi tên là đủ:** gọi $\mathbf e_j$ là vector có số $1$ ở vị trí $j$ và số $0$ ở mọi vị trí khác. Khi đó $A\mathbf e_j=\mathbf a_j$, và mỗi ánh xạ tuyến tính là ánh xạ của đúng một ma trận.

Chữ in đậm như $\mathbf x$ chỉ một vector, còn $x_1$ là số thứ nhất của vector ấy. Dấu ba chấm thay cho những số hạng không viết ra. Vector $\mathbf 0$ gồm toàn số 0. "Ánh xạ" là cách nói của nhà toán học khi mỗi thứ đưa vào cho ra đúng một thứ, như cỗ máy trong truyện. Trên mặt phẳng, $\mathbf e_1$ và $\mathbf e_2$ chính là hai mũi tên ngắn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ma trận | Bốn ô cửa sổ, hai chỗ dừng | Tả cả một phép biến đổi bằng vài con số |
| Cột | Chỗ dừng của một mũi tên ngắn | Đặt làm cỗ máy theo ý mình |
| $A\mathbf x$ | Ba phần cột này, một phần cột kia | Tìm chỗ đến của bất kỳ điểm nào |
| Tuyến tính | Lưới ô nghiêng đều tăm tắp | Biết rằng hai mũi tên là đủ |
| Gốc đứng yên | Ngôi nhà bị đóng đinh một góc | Thấy ngay điều ma trận chẳng làm được |
| Cỡ $m\times n$ | Máy của ông Edmund, vào ba số, ra hai số | Đổi bộ số này thành bộ số khác |

## Thử nghĩ xem

1. Cả bốn cửa sổ đều hiện số 0. Ngôi nhà sẽ ra sao, và mọi bức vẽ khác sẽ ra sao?
2. Một cỗ máy đưa mũi tên $(1,0)$ đến $(3,1)$ và đưa mũi tên $(1,1)$ đến $(4,3)$. Vậy $(0,1)$ đến đâu? Vì sao không cần nhìn cửa sổ mà vẫn biết?
3. Đơn nào ông Edmund cũng tính thêm 1 đồng xu tiền dây buộc, bất kể lớn nhỏ. Cỗ máy của ông còn tính đúng giá không?

::: {.answers}
**Đáp án.** 1. Mọi điểm đều về gốc, vì điểm nào cũng lấy một phần nào đó của hai cột toàn số 0. Ngôi nhà chỉ còn là một dấu chấm, và bức vẽ nào cũng vậy. 2. Mũi tên $(0,1)$ bằng $(1,1)$ trừ đi $(1,0)$, và cỗ máy giữ nguyên công thức ấy. Vậy mũi tên ấy dừng ở $(4,3)$ trừ $(3,1)$, tức là $(1,2)$. 3. Một mình cỗ máy thì không. Đơn hàng trống vẫn phải trả 1 đồng xu, mà ma trận thì luôn đưa vector $\mathbf 0$ về vector $\mathbf 0$. Máy tính được tiền hàng, còn tiền dây ông Edmund phải tự cộng vào sau.
:::

## Ghi chú lịch sử

**Ma trận hay khối?** Năm 1850, James Joseph Sylvester cần một cái tên cho bảng số hình chữ nhật. Ông gọi bảng ấy là "matrix", một từ cổ, chỉ cái nôi sinh ra vật khác, vì từ bảng ấy ông lập ra nhiều định thức. (Định thức là một con số tính từ một bảng vuông.) Sau đó bạn ông là Arthur Cayley xây cho các bảng số này một phép tính riêng. Không phải ai cũng thích cái tên ấy. Trong một cuốn sách năm 1867, Charles Dodgson, người mà ta quen gọi là Lewis Carroll, viết rằng ông thích chữ "Block", nghĩa là khối, hơn. Theo ông, "matrix" đúng ra phải là cái khuôn để đặt các đại lượng vào. Chiếc hộp có bốn ô cửa sổ của giáo sư Abel chính là một cái khuôn như thế.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", chữ M, MacTutor, Đại học St Andrews.*

**Con cá đi qua cỗ máy.** Năm 1917, nhà động vật học D'Arcy Thompson vẽ một loài cá biển nhỏ, *Argyropelecus olfersi*, lên lưới ô vuông. Rồi ông vẽ lại đúng đường nét ấy lên một tấm lưới có hai trục hợp với nhau góc 70 độ. Theo ông, hình thu được cho ra rất đúng dáng một loài cá họ hàng, *Sternoptyx diaphana*. Ông gọi phép biến đổi ấy là một phép trượt đơn giản. Ngôi nhà xiêu ở Hình 5 cũng đi qua một cỗ máy loại ấy.

*Nguồn: D'Arcy W. Thompson, On Growth and Form, Cambridge University Press, 1917, trang 748 và 749.*
