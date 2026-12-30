---
title: Một buổi chiều trong nhà kho gạch đỏ
form: 2
quote: "Ưm. Ưm ưm. Ưm ưm ưm?"
by: "Giáo sư Abel ngậm kẹo dừa, giữ đúng lời hứa không giải thích gì"
---

Giáo sư Abel đã hứa: chiều thứ bảy cứ làm thử đã, chưa ai thử thì chưa ai được giảng giải. Ông không tin mình cho lắm. Vì thế vừa thấy cô bé Alice và cậu bé Oliver ở cổng vườn, ông bỏ ngay một viên kẹo dừa to tướng vào miệng, rồi ngồi xuống cái thùng tưới úp ngược. Kẹo dừa cỡ ấy nhai đến chiều tối mới hết.

Trên bàn thợ đã bày sẵn giấy kẻ ô, bút chì, một cái kéo và một chiếc bánh quy vuông. Chiều nay có ba thí nghiệm. Thí nghiệm đầu cần bốn cái núm, thí nghiệm thứ hai cần kéo, thí nghiệm thứ ba cần bánh quy. Hết thí nghiệm thì đến chín câu đố, đáp án nằm cả ở cuối.

## Phòng thí nghiệm

### Một ngôi nhà, năm điều ước

Cỗ máy này bạn đã gặp ở truyện 3.1. Mặt trước máy có bốn ô cửa sổ, dưới mỗi ô là một cái núm. Cột trái là chỗ dừng của mũi tên $(1,0)$, cột phải là chỗ dừng của mũi tên $(0,1)$. Hôm nay có năm người khách, mỗi người mang đến một điều ước. Ai cũng vẽ sẵn một ngôi nhà nét đứt và muốn cỗ máy biến ngôi nhà nhỏ thành ngôi nhà ấy.

::: {.play #four-dials}
![Hình 1. Ngôi nhà nhỏ màu xanh, năm điều ước vẽ bằng nét đứt. Chấm đen là gốc tọa độ, tức điểm (0, 0).](figs/01-vi.svg)

**Bốn cái núm.** Hãy vặn bốn núm sao cho ngôi nhà nhỏ trùng khít với ngôi nhà nét đứt. Trong năm điều ước có hai điều mà không cỗ máy bốn ô nào làm được. Đoán trước xem đó là hai điều nào. Nếu chơi trên giấy, bạn chép lại ngôi nhà nhỏ, xem với mỗi điều ước thì $(1,0)$ và $(0,1)$ phải dừng ở đâu, rồi viết hai chỗ dừng ấy vào các ô cửa sổ thành hai cột.
:::

Bạn nào dùng bút chì thì đây là tọa độ các góc nhà.

| Ngôi nhà | Góc trái | Góc phải | Mép mái phải | Đỉnh mái | Mép mái trái |
|---|:---:|:---:|:---:|:---:|:---:|
| Ngôi nhà nhỏ | $(0,0)$ | $(2,0)$ | $(2,1)$ | $(1,2)$ | $(0,1)$ |
| 1. Trong gương | $(0,0)$ | $(-2,0)$ | $(-2,1)$ | $(-1,2)$ | $(0,1)$ |
| 2. Nằm ngủ | $(0,0)$ | $(0,2)$ | $(-1,2)$ | $(-2,1)$ | $(-1,0)$ |
| 3. Trong gió | $(0,0)$ | $(2,0)$ | $(3,2)$ | $(3,4)$ | $(1,2)$ |
| 4. Sang phải hai bước | $(2,0)$ | $(4,0)$ | $(4,1)$ | $(3,2)$ | $(2,1)$ |
| 5. Mái cao hơn | $(0,0)$ | $(2,0)$ | $(2,1)$ | $(1,3)$ | $(0,1)$ |

Mép mái là chỗ bức tường gặp mái nhà. Bạn nên nhìn kỹ mép mái trái: chỗ ấy nằm đúng ở điểm $(0,1)$, tức là đầu mũi tên ngắn thứ hai. Mép mái trái dừng ở đâu thì cột thứ hai ghi chỗ ấy. Còn mũi tên $(1,0)$ không chạm góc nào. Mũi tên ấy đi được nửa đường đến góc phải $(2,0)$, nên cột thứ nhất ghi một nửa chỗ dừng của góc phải. Các góc vẫn mang tên như ở ngôi nhà nhỏ. Vì thế trong gương, góc phải lại nằm bên trái.

### Khung cửa nghiêng và cái kéo

Ở truyện 3.3, bạn được nghe rằng cỗ máy có hai ô trên $a$, $b$ và hai ô dưới $c$, $d$ biến một ô vuông nhỏ thành khung cửa nghiêng có diện tích $ad-bc$. Hôm ấy mới chỉ nghe, chưa thấy tận mắt. Hôm nay đã có kéo.

Lấy cỗ máy $\begin{pmatrix}6&3\\2&4\end{pmatrix}$. Hai cột cho hai mũi tên $(6,2)$ và $(3,4)$, vậy khung cửa nghiêng có bốn góc $(0,0)$, $(6,2)$, $(9,6)$ và $(3,4)$. Bạn vẽ khung cửa lên giấy kẻ ô, cắt rời ra, rồi đoán xem trong đó có bao nhiêu ô vuông. Sau đó cắt thêm hai nhát.

1. Từ góc $(3,4)$ cắt thẳng đứng xuống. Một hình tam giác rời ra ở bên trái. Đẩy tam giác ấy sang bên phải, vừa khít, rồi lấy băng dính dán lại. Bây giờ hai cạnh bên đã đứng thẳng, mỗi cạnh cao 3 ô.
2. Từ góc $(9,3)$ cắt ngang sang trái. Một hình tam giác rời ra ở bên dưới. Đẩy tam giác ấy lên trên, cũng vừa khít.

![Hình 2. Đường nét đứt màu cam là hai nhát cắt. Sau mỗi nhát, một hình tam giác chuyển sang phía đối diện, không mảnh nào bị bỏ đi. Tam giác vừa chuyển sau cùng có viền cam đậm.](figs/02-vi.svg)

Trên bàn bây giờ là một hình chữ nhật rộng 6 ô, cao 3 ô, diện tích 18. Không mất mẩu giấy nào, nên khung cửa nghiêng lúc đầu cũng có diện tích 18. Công thức thì bảo $6\cdot4-3\cdot2=18$.

Cái kéo đã làm gì với các con số? Nhát thứ nhất lấy mũi tên thứ hai bớt đi một nửa mũi tên thứ nhất: $(3,4)$ thành $(0,3)$. Nhát thứ hai lấy mũi tên thứ nhất bớt đi $\frac23$ mũi tên thứ hai vừa có: $(6,2)$ thành $(6,0)$.

$$\begin{pmatrix}6&3\\2&4\end{pmatrix}\;\to\;\begin{pmatrix}6&0\\2&3\end{pmatrix}\;\to\;\begin{pmatrix}6&0\\0&3\end{pmatrix}$$

Đây chính là món thứ ba trong hộp xì gà của ông Edmund, món chuyên nhân một hàng với một số rồi cộng sang hàng khác. Lần này món ấy làm với cột, nên phải đứng bên phải ma trận. Cắt ra rồi đẩy sang chỗ khác thì diện tích không đổi, vậy món thứ ba cũng không bao giờ làm đổi diện tích.

Viết bằng chữ thì cũng thế. Nhát thứ nhất lấy mũi tên thứ hai $(b,d)$ bớt đi $\frac ba$ mũi tên thứ nhất $(a,c)$. Mũi tên thứ hai lúc ấy đứng thẳng, cao $d-\frac ba\cdot c$. Nhát thứ hai đặt mũi tên thứ nhất nằm ngang, bề rộng vẫn là $a$. Vậy hình chữ nhật có diện tích $a\cdot(d-\frac ba\cdot c)=ad-bc$. Làm như thế thì $a$ phải khác 0, và trong hình vẽ cả bốn số đều dương. Các trường hợp khác công thức vẫn đúng, nhưng ở đây bạn mới chỉ nghe nói thôi.

Bây giờ bạn tự vẽ những khung cửa khác. Nếu tính ra số âm thì cỗ máy đã lật mặt tờ giấy, và diện tích là số ấy bỏ dấu trừ. Bạn cũng thử hai mũi tên $(4,2)$ và $(2,1)$ xem. Lần này khỏi cần kéo, vì hai mũi tên nằm trên cùng một đường thẳng, chẳng có khung cửa nào mà cắt. Con số tính được là $4\cdot1-2\cdot2=0$.

### Chiếc bánh quy bị cắn

Ma trận đâu cứ phải lấy từ cửa hàng. Một động tác của bàn tay cũng có thể là ma trận, và khi ấy vẫn đúng những luật của cả chương: hai động tác gộp thành một tích, thứ tự có ý nghĩa, và có đường về. Thí nghiệm này cần một cái đĩa và một chiếc bánh quy vuông chỉ có hoa văn ở một mặt. Bạn cắn một góc bánh, cắn nhỏ thôi. Đặt bánh lên đĩa, mặt có hoa văn ở trên, vết cắn ở góc trên bên phải. Tâm chiếc bánh là gốc tọa độ, góc bị cắn là điểm $(1,1)$. Có hai động tác.

| Động tác | Tay làm gì | Cỗ máy, nhìn từ trên xuống |
|---|---|:---:|
| Quay, $T$ | Quay một phần tư vòng ngược chiều kim đồng hồ | $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ |
| Lật, $F$ | Lật từ phải sang trái như lật một trang sách | $\begin{pmatrix}-1&0\\0&1\end{pmatrix}$ |

Trước hết làm $T$ rồi làm $F$, và nhớ xem vết cắn nằm ở đâu. Đặt bánh lại như lúc đầu, lần này làm $F$ rồi mới làm $T$. Đoán trước đã: hai lần, chiếc bánh có nằm giống nhau không?

Hai tích ma trận cũng biết câu trả lời. Vẫn theo lệ cũ, động tác làm trước đứng bên phải:

$$FT=\begin{pmatrix}0&1\\1&0\end{pmatrix}\qquad TF=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}$$

Bạn cho góc bị cắn $(1,1)$ chạy qua từng tích, rồi so với chiếc bánh trên đĩa.

Bây giờ bạn cứ quay và lật tùy thích, theo thứ tự nào cũng được. Chiếc bánh có thể nằm theo bao nhiêu tư thế khác nhau? Vết cắn có bốn góc để ở, còn mặt trên là một trong hai mặt. Vậy nhiều nhất là $4\cdot2=8$ tư thế, và cả tám tư thế đều làm được.

![Hình 3. Mọi tư thế của chiếc bánh. Mũi tên xanh là quay một phần tư vòng ngược chiều kim đồng hồ, mũi tên cam là lật bánh. Các chấm là hoa văn.](figs/03-vi.svg)

Hình này cũng là một tấm bản đồ như bản đồ của bác Thomas ở truyện 3.8. Có tám nơi, và những đoạn đường quay là đường một chiều. Bạn nhìn các mũi tên xanh mà xem. Ở hàng trên chúng chạy sang phải, ở hàng dưới chúng chạy sang trái. Thứ tự có ý nghĩa là vì thế: khi bánh đã lật, một phần tư vòng quay dẫn về hướng ngược lại.

Đưa ngón tay theo các mũi tên, bạn sẽ thấy từ chỗ bắt đầu đến nơi nào cũng chỉ cần nhiều nhất ba động tác. Dù bạn đã làm một trăm động tác, vẫn có cách làm lại chỉ bằng ba động tác hoặc ít hơn. Bạn cũng sẽ tìm ra cách xóa một phần tư vòng quay mà không cần quay theo chiều kim đồng hồ: lật, quay, lật. Viết bằng ma trận là $FTF=T^{-1}$.

Cả hai động tác đều có đường về, nên làm bao nhiêu động tác liên tiếp cũng có đường về. Riêng động tác cuối cùng của buổi chiều thì không. Động tác ấy do Oliver làm, và trên đĩa chỉ còn vụn bánh.

## Câu đố

1. Ma trận $P$ có 3 hàng 2 cột, ma trận $Q$ có 4 hàng 3 cột. Mỗi ma trận nhận vào mấy số và cho ra mấy số? Trong hai tích $PQ$ và $QP$, tích nào tồn tại, và tích ấy có cỡ bao nhiêu?
2. Cho giấy chạy hai lần qua cỗ máy $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ thì mọi thứ lại như cũ. Vậy nghịch đảo của máy này là chính máy này, và $I$ cũng thế. Hãy tìm thêm hai cỗ máy như vậy.
3. Hai cỗ máy $A$ và $B$ cùng cỡ, máy nào cũng có cần gạt TRỞ LẠI. $AB$ có chắc chắn có cần gạt không? Còn $A+B$?
4. Ma trận $A$ có 3 hàng 5 cột. Các ma trận $A^{\mathsf T}$, $A^{\mathsf T}A$ và $AA^{\mathsf T}$ có cỡ bao nhiêu? Trong ba ma trận ấy, những ma trận nào chắc chắn đối xứng?
5. Có người làm mất bảng số, chỉ còn giữ tấm thẻ của Alice $L=\begin{pmatrix}1&0\\3&1\end{pmatrix}$ và phần còn lại $U=\begin{pmatrix}2&1\\0&4\end{pmatrix}$. Hãy giải $LU\mathbf x=(5,19)$ mà không tính tích $LU$.
6. Một cỗ máy mười sáu ô cửa sổ được cắt thành bốn khối $\begin{pmatrix}A&B\\0&D\end{pmatrix}$, trong đó $A$ và $D$ khả nghịch. Còn $B$ thì ta không biết gì. Cỗ máy lớn có khả nghịch không?
7. Bác Thomas ao ước một thị trấn có năm nơi, nơi nào cũng có đúng ba con đường. Đường nào cũng đi được hai chiều, và không có con đường nào từ một nơi vòng về chính nơi ấy. Vì sao không ai xây được thị trấn này? Hãy nghĩ đến ma trận kề, hoặc nghĩ đến các đầu đường.
8. Cho mũi tên $(1,0)$ chạy qua cỗ máy $\begin{pmatrix}0&-1\\1&1\end{pmatrix}$, lấy kết quả cho chạy qua máy lần nữa, rồi cứ thế tiếp tục. Đến lần thứ mấy thì mũi tên về nhà? Từ đó suy ra điều gì cho mọi mũi tên khác?
9. Cỗ máy $\begin{pmatrix}1&2&5\\4&3&2\end{pmatrix}$ của ông Edmund nhận số hộp trà, số túi đường và số bao bột, rồi cho ra khối lượng tính bằng ki-lô-gam và giá tính bằng đồng xu. Hãy tính cả hai cho đơn hàng 20 túi đường, và cho đơn hàng 11 hộp trà, 2 túi đường với 5 bao bột. Kết quả cho biết điều gì về cần gạt của cỗ máy này?

::: {.answers}
**Đáp án.** *Năm điều ước.* Điều 1, 2 và 3 làm được, với các ma trận $\begin{pmatrix}-1&0\\0&1\end{pmatrix}$, $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ và $\begin{pmatrix}1&1\\0&2\end{pmatrix}$. Điều 4 không làm được, vì góc nhà $(0,0)$ phải dời đi, mà ma trận nào cũng để điểm ấy đứng yên. Điều 5 cũng không làm được. Nền nhà và mép mái trái phải giữ nguyên, tức là $(1,0)$ và $(0,1)$ đứng yên. Khi đó mọi điểm đều đứng yên, kể cả đỉnh mái. *Chiếc bánh quy.* Hai lần bánh nằm khác nhau. $FT$ đưa $(1,1)$ về $(1,1)$, vết cắn ở góc trên bên phải. $TF$ đưa $(1,1)$ đến $(-1,-1)$, vết cắn ở góc dưới bên trái. Cả hai lần mặt nhẵn đều ở trên.

1. $P$ nhận 2 số và cho ra 3 số. $Q$ nhận 3 số và cho ra 4 số. Trong tích $QP$, máy $P$ làm trước, và 3 số máy ấy cho ra vừa với $Q$. Vậy $QP$ tồn tại, có 4 hàng 2 cột. $PQ$ không tồn tại, vì $Q$ cho ra 4 số mà $P$ chỉ nhận 2.

2. Chẳng hạn phép lật $\begin{pmatrix}-1&0\\0&1\end{pmatrix}$ và phép quay nửa vòng $\begin{pmatrix}-1&0\\0&-1\end{pmatrix}$. Còn có những cỗ máy lạ hơn, như $\begin{pmatrix}1&1\\0&-1\end{pmatrix}$. Bạn cứ bình phương lên thì thấy.

3. $AB$ chắc chắn có: xóa việc của $A$ trước, rồi xóa việc của $B$, nên $(AB)^{-1}=B^{-1}A^{-1}$. Với $A+B$ thì không chắc. Nếu $A=I$ và $B=-I$, cả hai đều có cần gạt, nhưng tổng là ma trận toàn số 0, mà ma trận ấy thì chẳng có cần gạt nào.

4. $A^{\mathsf T}$ cỡ $5\times3$, $A^{\mathsf T}A$ cỡ $5\times5$, $AA^{\mathsf T}$ cỡ $3\times3$. Hai ma trận sau luôn đối xứng. $A^{\mathsf T}$ thì còn không phải ma trận vuông.

5. Xuống cầu thang với $L\mathbf c=(5,19)$: $c_1=5$, $c_2=19-3\cdot5=4$. Lên cầu thang với $U\mathbf x=(5,4)$: $x_2=\tfrac44=1$, $x_1=\tfrac{5-1}2=2$. Vậy $\mathbf x=(2,1)$.

6. Có. Bắt đầu từ nhóm dưới: $D$ khả nghịch, nên từ phần dưới của kết quả ta tìm lại được phần dưới của đầu vào. Khi ấy ta biết $B$ đã cộng thêm bao nhiêu vào phần trên. Bớt chỗ ấy đi rồi xóa việc của $A$. Các số trong $B$ là gì cũng được.

7. Mỗi hàng trong năm hàng của bảng có tổng bằng 3, vậy tất cả các số trong bảng cộng lại được 15. Nhưng con đường nào cũng được đếm hai lần, mỗi đầu đường một lần. Tổng ấy phải là số chẵn, mà 15 là số lẻ.

8. Mũi tên lần lượt đến $(0,1)$, $(-1,1)$, $(-1,0)$, $(0,-1)$, $(1,-1)$ rồi về $(1,0)$. Tất cả là sáu lần. Mũi tên $(0,1)$ cũng nằm trên vòng đi ấy, nên sau sáu lần cũng về nhà. Mọi mũi tên khác đều ghép từ hai mũi tên này, vậy mũi tên nào cũng về. Lũy thừa bậc sáu của ma trận này là $I$.

9. Cả hai đơn hàng đều nặng 40 ki-lô-gam và giá 60 đồng xu. Hai đơn hàng khác nhau cho cùng một cặp số, nên có lắp cần gạt cũng không biết được đơn nào đã đi vào. Cỗ máy nào nhận ba số mà chỉ cho ra hai số cũng như thế. Nói theo Chương 2: hai phương trình không đủ để xác định ba ẩn.
:::

## Sổ tay của cả chương

| Truyện | Ý tưởng | Hình ảnh để nhớ | Trả lời câu hỏi nào |
|---|---|---|---|
| 3.1 | Ma trận | Bốn ô cửa sổ, hai chỗ dừng | Làm sao vài con số dời được mọi điểm trên tờ giấy? |
| 3.1 | Điều ma trận không làm được | Ngôi nhà bị đóng đinh một góc | Điều ước này có làm được không? |
| 3.2 | Tích $AB$ | Hai cỗ máy trên băng chuyền chạy từ phải sang trái | Hai bước gộp lại thành gì, bước nào làm trước? |
| 3.3 | Nghịch đảo $A^{-1}$ | Cần gạt mang chữ TRỞ LẠI | Quay về bằng cách nào? |
| 3.3 | Suy biến | Hươu và nhím hóa thành một cái vạch | Khi nào không có đường về? |
| 3.4 | Ma trận sơ cấp | Ba món trong hộp xì gà | Một cỗ máy ghép từ những bước nhỏ nào? |
| 3.5 | Chuyển vị $A^{\mathsf T}$ | Một cuốn sổ nằm nghiêng | Cùng bảng ấy, nhìn từ phía bên kia thì thấy gì? |
| 3.6 | Khối | Cỗ máy cưa làm bốn mảnh | Cái gì ảnh hưởng đến cái gì, cái gì thì không? |
| 3.7 | $A=LU$ | Xuống cầu thang rồi lên cầu thang | Một bảng số, một trăm bài toán, giải sao cho nhanh? |
| 3.8 | $M^k$ | Khu rừng và cây cầu, cách lâu đài một đoạn đường | Đi đúng $k$ đoạn đường thì có bao nhiêu cách? |

::: {.verse}
**Kiểm kê nhà kho**

| Một hộp bốn ô cửa,
| Một cái khe, một khay.
| Một cần gạt TRỞ LẠI
| Dành cho lúc lỡ tay.
|
| Máy ép: thiếu cần gạt,
| Hai cái vạch giống nhau.
| Vạch nào hươu, nào nhím?
| Đành chịu, ai biết đâu.
|
| Ba món, một hộp nhỏ,
| Không thừa con ốc nào.
| Hai thư ký, hai sổ,
| Một tổng, vẫn ồn ào.
|
| Bác đưa thư còn đếm
| Đường đến cổng lâu đài.
| Bánh quy vuông: một cái.
| Ơ kìa, hết rồi. Ai?
:::

## Cánh cửa tiếp theo

Trước khi khóa cửa nhà kho, Alice quét vụn bánh và nhặt được hai mẩu giấy dưới gầm bàn thợ. Mẩu thứ nhất viết $1+2x$, mẩu thứ hai viết $3+4x$. Ai đó đã cộng hai mẩu lại và ghi kết quả ở dưới: $4+6x$.

Cô lấy một mẩu giấy khác, viết $(1,2)+(3,4)=(4,6)$. Rồi cô nhân đôi mẩu thứ nhất, được $2+4x$, và nhân đôi mũi tên $(1,2)$, được $(2,4)$. Từng bước một, số ở hai bên đổi y như nhau. Vậy mà $1+2x$ đâu có chiều dài để lấy thước đo, cũng chẳng chỉ về hướng nào.

Cô đưa mấy mẩu giấy cho giáo sư xem. Ông vừa nhai hết viên kẹo dừa, và trông ông như có cả một bụng chuyện muốn nói. Ông liếc nhìn đồng hồ. Vẫn còn là thứ bảy. Thế là ông chỉ rút trên giá xuống một cuốn sách bìa xanh thẫm, đặt vào tay cô, rồi ra mở cổng vườn cho hai bạn. Trên bìa có mấy chữ *Không gian vector*.

Có chăng một thế giới vắng mũi tên mà vẫn giữ đúng những luật ấy?
