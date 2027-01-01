---
title: Hai hàng rào
form: 2
quote: "Lúc tôi ra về thì cái tháp vẫn thẳng. Tôi chỉ nói được đến thế."
by: "Người thợ xây, trả lời tờ báo của thung lũng"
---

Không ai hiểu con mèo lên đó bằng cách nào. Euclid đi dọc mép tháp, thong thả từng bước, và nhìn xuống đám người bên dưới như thể họ đến muộn.

Cái tháp đứng sau ga cuối cùng. Nó tròn, tường dựng thẳng đứng, và một người thợ xây cẩu thả đã cưa nó theo đường chéo, thành ra mép tháp có phía cao, phía thấp. Bây giờ phải dựng một cột thu lôi ở chỗ cao nhất của mép ấy. Người mang cột tới là bác sửa đường, vì mép tường cũng là một con đường, nếu ta là mèo.

Trong tay bác có bản vẽ của người thợ. Mọi độ dài tính bằng mét, kể từ một cái mốc ở chính giữa tháp, cách sàn một quãng: $x$ về phía đông, $y$ về phía bắc và $z$ lên cao. Chỗ nào trên tường cũng thỏa mãn

$$x^2+y^2=1$$

còn lưỡi cưa chạy theo một tấm ván nghiêng, và chỗ nào trên ván cũng thỏa mãn

$$x+y+z=1$$

Mép tháp gồm những chỗ thỏa mãn cả hai quy định. Trên đó, chỗ nào cao nhất?

![Hình 1. Bức tường và tấm ván nghiêng gặp nhau theo một chiếc vòng. Chỗ thấp nhất và chỗ cao nhất nằm đối diện nhau.](figs/01-vi.svg)

## Hỏi từng quy định một

"Tường là một hàng rào, ván là hàng rào thứ hai," Oliver nói. "Tớ sẽ hỏi từng cái một." Riêng bức tường thì dựng đứng lên cao bao nhiêu cũng được, nên không có chỗ cao nhất. Riêng tấm ván thì cứ lên mãi về phía tây nam. Cậu tưởng tượng mình đi theo tấm ván, ra khỏi tháp, qua sân, qua cây mận nhà hàng xóm, và mỗi bước lại lên cao hơn. Không hàng rào nào có câu trả lời. Phải cả hai cùng giữ thì mới có mép tháp.

Cô bé Alice bèn đi vòng quanh tháp. Trên mép tháp, độ cao là $z=1-x-y$, và ở vài chỗ thì tính rất nhanh.

| Chỗ trên tường | Nằm ở phía | Độ cao $z$ |
|---|---|---:|
| $x=1,\ y=0$ | đông | 0 |
| $x=0,\ y=1$ | bắc | 0 |
| $x=-1,\ y=0$ | tây | 2 |
| $x=-0{,}6,\ y=-0{,}8$ | giữa tây và nam | **2,4** |
| $x=0,\ y=-1$ | nam | 2 |

![Hình 2. Đi một vòng quanh tháp: độ cao của mép tháp ở mọi phía.](figs/02-vi.svg)

Từ phía đông, mép tháp thoạt đầu xuống thấp hơn cái mốc một chút, rồi mới lên. Chỗ tốt nhất trong bảng nằm đâu đó giữa tây và nam. Nhưng nó có phải là chỗ tốt nhất trong tất cả không?

## Mũi tên pha từ hai mũi tên

Trên bản đồ quanh nhà gỗ, tại chỗ cao nhất của con đường, mũi tên của độ cao vuông góc với đường, nếu không thì nhích một bước dọc đường sẽ lên được nữa. Lý lẽ ấy vẫn đúng với một con đường lơ lửng giữa không trung. Độ cao là $f=z$, với mũi tên $(0;0;1)$ chỉ thẳng lên trời. Tại chỗ cao nhất, mũi tên này phải vuông góc với chiếc vòng.

Nhưng trong không gian có rất nhiều mũi tên vuông góc với một con đường. Tại một chỗ trên vòng, chúng lấp đầy cả một mặt phẳng, như các nan hoa quanh trục bánh xe. Ta đã biết hai trong số đó. Mũi tên của tường là $(2x;2y;0)$, chỉ thẳng ra ngoài. Mũi tên của ván là $(1;1;1)$. Mỗi mũi tên vuông góc với bề mặt của nó, mà chiếc vòng thì nằm trên cả hai bề mặt.

![Hình 3. Mọi mũi tên vuông góc với chiếc vòng lấp đầy một mặt phẳng. Bên trái: một đoạn rất ngắn của chiếc vòng, trông như thẳng, và các mũi tên quanh nó. Bên phải: mũi tên nâu mảnh là trọn mũi tên của tường, phần đậm là 0,707 lần mũi tên ấy. Cộng với mũi tên của ván, nó cho mũi tên thẳng đứng.](figs/03-vi.svg)

Nếu hai mũi tên này không cùng nằm trên một đường thẳng thì mọi mũi tên của mặt phẳng đều pha được từ chúng, như pha màu: bấy nhiêu phần mũi tên này, bấy nhiêu phần mũi tên kia. Đại số tuyến tính gọi thứ pha được ấy là một **tổ hợp tuyến tính**. Tại chỗ cao nhất, mũi tên của độ cao cũng pha được như vậy. Có hai số $\lambda$ và $\mu$ (chữ thứ hai cũng là chữ Hy Lạp, đọc là "muy") sao cho

$$(0;0;1)=\lambda\,(2x;2y;0)+\mu\,(1;1;1)$$

Cuối truyện trước, ta đã hỏi con số sẽ thuộc về quy định nào. Câu trả lời là mỗi quy định có một con số riêng, vậy ở đây có hai **nhân tử**.

Ở phía tây, tại $(-1;0;2)$, không pha được như thế. Hai mũi tên ở đó là $(-2;0;0)$ và $(1;1;1)$. Muốn có số $1$ ở cuối thì phải lấy $\mu=1$, nhưng khi ấy ở giữa cũng có một số $1$. Mũi tên của tường có số $0$ ở giữa, nên nhân nó với số nào cũng không khử được số $1$ này. Vậy tại đó mép tháp chưa ngang. Nhích một bước về phía nam là lên.

## Chỗ cao nhất

Bây giờ ta đọc lần lượt ba con số. Số cuối cùng cho $1=\mu$. Hai số đầu cho $0=2\lambda x+1$ và $0=2\lambda y+1$. Vậy $x$ và $y$ bằng nhau, cùng bằng $-\frac1{2\lambda}$, và bức tường đòi $2x^2=1$.

| Chỗ | Độ cao | $\lambda$ của tường | $\mu$ của ván |
|---|---:|---:|---:|
| $x=y=-\frac1{\sqrt2}$, tây nam | $1+\sqrt2\approx2{,}414$ | $\frac1{\sqrt2}\approx0{,}707$ | 1 |
| $x=y=\frac1{\sqrt2}$, đông bắc | $1-\sqrt2\approx-0{,}414$ | $-\frac1{\sqrt2}$ | 1 |

Chỗ cao nhất và chỗ thấp nhất chắc chắn phải có: chiếc vòng nằm trong một khoảng không gian bị chặn và chứa mọi điểm biên của nó. Mà ta chỉ tìm được hai ứng viên. Vậy độ cao lớn nhất là $1+\sqrt2$, độ cao nhỏ nhất là $1-\sqrt2$, thấp hơn cái mốc một chút.

Khi bác sửa đường mang cột thu lôi tới phía tây nam thì chỗ đã có chủ. Euclid nằm ngay đó và ngủ.

Hai con số này cũng là những cái giá. Nếu tường theo quy định $x^2+y^2=1{,}01$ thì tháp rộng ra một chút, và cũng cách tính ấy cho độ cao $1+\sqrt{2{,}02}$, tức là thêm khoảng $0{,}0071$, bằng $0{,}707$ lần $0{,}01$. Nếu đặt lưỡi cưa ở $x+y+z=1{,}01$ thì cả mép tháp lên thêm đúng $0{,}01$, và giá là $1$. Mỗi nhân tử cho biết nới quy định **của nó** thì được gì, trong khi quy định kia giữ nguyên. Lý do cũng như ở cái ghế. Một bước nhỏ từ chỗ cao nhất cũ sang mép tháp mới làm $x^2+y^2$ tăng $0{,}01$, còn $x+y+z$ không tăng. Mũi tên của độ cao lại pha từ hai mũi tên kia, nên bước ấy nâng ta lên khoảng $\lambda\cdot0{,}01+\mu\cdot0$.

## Nhìn từ trên xuống

Giáo sư Abel đứng dưới đường ngắm cái tháp, ngắm tấm ván, ngắm hai chữ Hy Lạp, rồi hỏi liệu có cách nào đỡ tốn hơn không. Ở đây thì có. Nhìn thẳng từ trên xuống, mép tháp là đường tròn $x^2+y^2=1$, và độ cao ở mỗi chỗ là $1-x-y$. Tấm ván đã được dùng hết để khử $z$. Còn lại là một bản đồ với một con đường, y như trên núi.

![Hình 4. Vẫn mép tháp ấy, nhìn từ trên xuống. Các đường mức của tấm ván là đường thẳng, và có hai đường chỉ chạm vào đường tròn.](figs/04-vi.svg)

Nếu từ một quy định tính được một ẩn theo các ẩn kia thì có thể đem thay vào, và ta bớt được một quy định. Cách ấy ngắn hơn, nhưng có hai cái dở. Từ nhiều quy định ta không tính ra được ẩn nào, và cái giá của quy định đã dùng hết thì không còn hiện ra nữa.

## Khi hai hàng rào vẫn chưa đủ

Muốn pha được thì phải có một điều kiện: hai mũi tên không cùng nằm trên một đường thẳng. Có một tấm ván cũ dựng thẳng đứng, áp sát tường tháp ở phía đông, theo quy định $x=1$. Bức tường và tấm ván này có chung một đường thẳng đứng, gồm các chỗ $(1;0;z)$. Ta thử tìm trên đó chỗ nằm xa nhất về phía bắc.

![Hình 5. Tấm ván đứng chạm tường theo một đường thẳng. Cả hai mũi tên đều chỉ về đông, pha cách nào cũng không ra mũi tên chỉ về bắc.](figs/05-vi.svg)

Câu hỏi này hơi lạ, vì chẳng chỗ nào xa hơn chỗ nào. Trên cả đường thẳng ấy, $f=y$ bằng $0$, nên chỗ nào cũng là chỗ tốt nhất. Nhưng hãy nhìn các mũi tên. Tường có $(2;0;0)$, ván có $(1;0;0)$, còn $f$ có $(0;1;0)$. Pha hai mũi tên cùng chỉ về đông thì không bao giờ được mũi tên chỉ về bắc. Có chỗ tốt nhất mà không có nhân tử. Hai mũi tên trên cùng một đường thẳng chỉ lấp được đường thẳng ấy, chứ không lấp được cả mặt phẳng vuông góc với con đường.

Có ba quy định hay nhiều hơn thì cách làm vẫn thế. Mỗi quy định góp một mũi tên và một con số, và không mũi tên nào được phép pha ra từ các mũi tên còn lại. Trong cơ học, những con số ấy gắn với các lực. Hãy hình dung một hạt cườm nặng và nhẵn nằm yên ở chỗ có một bức tường và một tấm ván cùng giữ nó. Cả hai đều đẩy hạt cườm, mỗi bên đẩy vuông góc với bề mặt của mình. Nếu $f$ là trọng lượng hạt cườm nhân với độ cao của nó thì lực đẩy của mỗi bên lớn bằng nhân tử nhân với độ dài mũi tên.

## Con đường đã đi

![Hình 6. Từ cái tháp cưa lệch đến mỗi quy định một con số.](figs/06-vi.svg)

Cột thu lôi được bắt vít cách chỗ cao nhất một gang tay. Bác sửa đường không muốn đánh thức ai.

::: {.verse}
**Mép tháp**

| Tường bảo: cứ lên cao
| Cao chừng nào cũng được.
| Ván bảo: cứ cất bước
| Qua cây mận, bờ rào.
|
| Nơi ván gặp bức tường
| Còn một vòng đá nhỏ.
| Chỗ cao nhất trên đường
| Mèo đen nằm ngủ đó.
:::

Trên đường về, mọi người đi ngang qua bảo tàng. Trong vườn bảo tàng có một quả trứng đá rất lớn, nằm đó đã nhiều năm. Trứng rỗng ruột, và bà giám đốc từ lâu đã muốn đặt vào lòng trứng một cái hộp đựng đồ nghề. Bà muốn cái hộp lớn nhất. Trong một quả trứng thì cái hộp lớn được đến đâu?

## Bí mật toán học

> **Nhiều quy định.** Cho $f$ và $g_1,\dots,g_k$ có các đạo hàm riêng liên tục trong $\mathbb R^n$, với $k<n$. Giả sử $f$ có cực đại hoặc cực tiểu địa phương tại $\mathbf a$ trên tập mọi chỗ thỏa mãn $g_1=c_1,\ \dots,\ g_k=c_k$. Giả sử các mũi tên $\nabla g_1(\mathbf a),\dots,\nabla g_k(\mathbf a)$ độc lập tuyến tính. Khi đó có các số $\lambda_1,\dots,\lambda_k$, và chỉ có một cách chọn, sao cho
> $$\nabla f(\mathbf a)=\lambda_1\nabla g_1(\mathbf a)+\dots+\lambda_k\nabla g_k(\mathbf a).$$

Cách đọc các ký hiệu: $\mathbb R^n$ là không gian có $n$ tọa độ, ở cái tháp thì $n=3$. Có $k$ quy định, ở cái tháp thì $k=2$, và $\lambda_1$, $\lambda_2$ ở đó được gọi là $\lambda$ và $\mu$. Độc lập tuyến tính nghĩa là không mũi tên nào pha được từ những mũi tên còn lại. Với hai mũi tên thì điều đó có nghĩa là chúng không cùng nằm trên một đường thẳng, và không mũi tên nào bằng $0$. Còn việc ở gần $\mathbf a$ các quy định thật sự để lại một con đường trơn, hay một bề mặt trơn, thì vẫn là định lý hàm ẩn của Chương 8, và ta dùng nó mà không chứng minh lại.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai quy định | Tường và ván để lại một chiếc vòng | Mô tả một con đường trong không gian |
| Mũi tên vuông góc với đường | Nan hoa quanh trục bánh xe | Thấy những mũi tên nào có thể có |
| Mũi tên pha | Mấy phần tường, mấy phần ván | Viết chỗ tốt nhất thành phương trình |
| Hai nhân tử | 0,707 cho tường, 1 cho ván | Biết cái giá của từng quy định |
| Thay một quy định vào | Cái tháp nhìn từ trên xuống | Bớt một quy định, nếu tính ra được một ẩn |
| Mũi tên độc lập | Tấm ván cũ áp sát tường | Biết khi nào được dùng quy tắc |

## Thử nghĩ xem

1. Từ chỗ phía bắc $(0;1;0)$, đi một đoạn ngắn dọc mép tháp về phía tây. Mép tháp lên hay xuống? Hãy nhìn $z=1-x-y$.
2. Dùng các mũi tên để chỉ ra rằng chỗ phía đông $(1;0;0)$ không thể là chỗ thấp nhất.
3. Trên mặt cầu $x^2+y^2+z^2=1$ và mặt phẳng $y+z=1$, chỗ chung nào nằm xa nhất về phía đông? Hãy tìm $x$ lớn nhất bằng hai nhân tử, hoặc bằng cách thay một quy định vào.

::: {.answers}
**Lời giải.** 1. Đi về phía tây thì $x$ thành số âm, còn $y$ lúc đầu hầu như không đổi, vì ở đó đường tròn chạy đúng theo phương đông tây. Vậy $z$ tăng, và mép tháp đi lên. 2. Ở đó hai mũi tên là $(2;0;0)$ và $(1;1;1)$. Muốn được $(0;0;1)$ thì phải có $\mu=1$, nhưng khi ấy số ở giữa là $1$ chứ không phải $0$. Không pha được, nên chỗ này không cao nhất mà cũng không thấp nhất. 3. Với $z=1-y$, mặt cầu cho $x^2=1-y^2-(1-y)^2=\frac12-2\left(y-\frac12\right)^2$. Giá trị lớn nhất là $\frac12$, khi $y=z=\frac12$. Vậy $x=\frac1{\sqrt2}$. Dùng mũi tên thì $(1;0;0)=\lambda(2x;2y;2z)+\mu(0;1;1)$ cho ngay $y=z$.
:::

## Ghi chú lịch sử

**Một quy tắc cực kỳ đơn giản.** Trong cuốn sách năm 1788, Lagrange hỏi khi nào thì những vật bị ràng buộc với nhau bởi nhiều điều kiện sẽ đứng yên. Ông trả lời bằng một quy tắc mà chính ông gọi là cực kỳ đơn giản. Lấy tổng ứng với các lực, rồi mỗi điều kiện góp thêm một số hạng, có kèm một hệ số chưa biết. Sau đó xử lý tất cả như một bài toán tìm giá trị lớn nhất và nhỏ nhất bình thường, và cuối cùng khử các hệ số chưa biết khỏi những phương trình. Vài trang sau, ông cho các hệ số ấy một ý nghĩa: có thể xem những số hạng thêm vào như các lực tác dụng vuông góc với bề mặt của các điều kiện. Với ông, tường và ván hẳn là hai vật đang đẩy.

*Nguồn: J.-L. Lagrange, "Méchanique analitique", Paris 1788, phần thứ nhất, trang 45 đến 48, bản chụp tại archive.org.*
