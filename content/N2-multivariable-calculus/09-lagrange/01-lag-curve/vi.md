---
title: Ngay bên cạnh đỉnh
form: 2
quote: "Ghế này được phép dời tới bất cứ chỗ nào trên đường. Không được dời lên đỉnh. Đã có người thử."
by: "Phiếu giao việc, dán dưới gầm ghế"
---

Bác sửa đường leo dốc lên tới nơi, lưng cõng một cái ghế dài, miệng ngậm bốn con vít, nên phải một lúc lâu mọi người mới hiểu bác muốn gì. Bác trông nom các con đường ở vùng núi phía trên ga cuối cùng của đường sắt. Trong đó có một con đường thẳng tắp đi ngang qua bên cạnh đỉnh núi mà không lên tới đỉnh.

Trên ghế có tấm biển đồng, khắc sẵn dòng chữ ĐIỂM CAO NHẤT CỦA CON ĐƯỜNG NÀY. Thợ khắc nhanh tay hơn thợ đo. Tấm biển đã xong, lại đắt hơn cả cái ghế, thành ra bây giờ phải đi tìm cho nó một chỗ xứng đáng.

Cô bé Alice trải bản đồ ra. Giữa bản đồ là một căn nhà gỗ, ở vị trí $(0;0)$. Mỗi vị trí có hai số: số thứ nhất là số ki-lô-mét tính từ nhà gỗ về phía đông, số thứ hai là số ki-lô-mét về phía bắc. Những nét mảnh trên bản đồ là đường mức: mỗi đường nối những chỗ cao bằng nhau. Đỉnh núi ở $(1;1)$, cao $1600$ mét. Con đường chạy chéo bản đồ từ phía tây bắc xuống phía đông nam. Nó đi qua $(0;1)$, cách nhà gỗ một ki-lô-mét về phía bắc, rồi qua $(1;0)$, cách nhà gỗ một ki-lô-mét về phía đông, và chỗ nào trên đường cũng có hai số cộng lại bằng $1$:

$$x+y=1$$

![Hình 1. Bản đồ quanh nhà gỗ, cứ 50 mét có một đường mức. Các đường mức đậm có ghi độ cao. Con đường màu cam đi ngang qua bên cạnh đỉnh.](figs/01-vi.svg)

Một quy định như thế, cho biết ta được phép đứng ở đâu, gọi là một **ràng buộc**. Chỗ cao nhất trong những chỗ được phép là **cực đại có ràng buộc**, chỗ thấp nhất là cực tiểu có ràng buộc. Cả ngọn núi thì có đỉnh của nó. Nhưng với người không được rời khỏi đường thì chỗ nào là cao nhất?

## Con đường không có điểm cao nhất

Cậu Oliver biết cách tìm chỗ cao nhất. Trong Chương 7, người ta áp một tấm ván phẳng lên mặt núi, và ở đỉnh thì ván nằm ngang, vì từ đó đi về hướng nào mặt đất cũng không lên nữa. Trên bản đồ này ván chỉ nằm ngang ở bốn chỗ: đỉnh $(1;1)$, chỗ trũng $(-1;-1)$ và hai đèo $(1;-1)$, $(-1;1)$. Cộng hai số của từng chỗ thì được $2$, $-2$, $0$ và $0$. Không tổng nào bằng $1$, vậy không chỗ nào nằm trên đường.

"Thế thì đường của bác không có điểm cao nhất," Oliver kết luận, "bác cõng ghế về thôi ạ." Bác sửa đường đặt ghế xuống và ngồi lên.

Ngày nào bác cũng đi con đường này, và ngày nào cũng có một chỗ mà bác thôi thở dốc để bắt đầu huýt sáo. Alice bèn ngồi tính. Độ cao trên bản đồ này, tính bằng mét, là

$$h(x;y)=1200+100\,(3x-x^3+3y-y^3)$$

Đi trên đường thì $y$ chính là $1-x$. Thay vào, các lũy thừa bậc ba triệt tiêu nhau, chỉ còn lại $h=1475-300\left(x-\frac12\right)^2$. (Xa tít ở mép tây của bản đồ, tại $(-2;1)$, công thức này lại cho $1600$ mét lần nữa. Trong truyện này không ai tới đó, nhưng đến truyện thứ năm thì chỗ ấy sẽ có chuyện.)

| Chỗ trên đường | $(0;1)$ | $(\frac14;\frac34)$ | $(\frac12;\frac12)$ | $(\frac34;\frac14)$ | $(1;0)$ |
|---|---:|---:|---:|---:|---:|
| Độ cao (mét) | 1400 | 1456,25 | **1475** | 1456,25 | 1400 |

![Hình 2. Độ cao dọc theo con đường. Chỗ giữa cao nhất, từ đó đi về phía nào đường cũng chỉ xuống. Độ cao trong hình đã được kéo giãn nhiều lần: thật ra trên 700 mét đi từ (0; 1) tới ghế, đường chỉ lên 75 mét.](figs/02-vi.svg)

Bình phương không bao giờ nhỏ hơn $0$. Vậy trên đường không có chỗ nào cao quá $1475$ mét, và cái ghế phải đặt ở $(\frac12;\frac12)$. Mọi người khiêng ghế tới đó. Lạ một điều là mặt đất dưới chân ghế chẳng bằng phẳng chút nào. Ai ngồi lên cũng thấy sườn núi dựng lên trước mặt, còn nước trà thì dồn về một bên chén.

## Cắt ngang và chạm

Vậy ở chỗ cao nhất của một con đường, mặt núi không nhất thiết phải bằng phẳng. Không có công thức trong tay thì nhận ra chỗ ấy bằng cách nào? Hãy nhìn đường mức đi qua hai chỗ sau đây.

![Hình 3. Bên trái: ở (1/4; 3/4) con đường cắt ngang đường mức. Bên phải: ở (1/2; 1/2) con đường chỉ chạm vào đường mức. Phía cao hơn được tô đậm.](figs/03-vi.svg)

Ở $(\frac14;\frac34)$, con đường cắt ngang đường mức $1456{,}25$ mét. Một bên đường mức là đất cao hơn, bên kia là đất thấp hơn. Con đường đi từ bên này sang bên kia, nên trong hai lối đi thì có một lối lên. Chỗ này chưa phải chỗ cao nhất.

Ở $(\frac12;\frac12)$, con đường tới sát đường mức $1475$ mét, chạm vào rồi lại rời ra. Phần đất cao hơn nằm hết ở phía bên kia đường mức, mà con đường thì không có đoạn nào bên ấy. Tại chỗ cao nhất, con đường và đường mức chạy **cùng một phương**.

Điều này đo được bằng mũi tên. Trong Chương 4, mỗi chỗ trên bản đồ được gắn một mũi tên, gọi là gradient, ký hiệu là $\nabla h$. Hai số của nó là độ dốc khi đi thẳng về đông và khi đi thẳng về bắc. Mũi tên chỉ lối lên dốc nhất và vuông góc với đường mức. Trên bản đồ này,

$$\nabla h(x;y)=\big(300(1-x^2);\ 300(1-y^2)\big)$$

tính bằng số mét lên cao trên một ki-lô-mét đường, cũng là số mi-li-mét lên cao trên một mét đường. Bây giờ ta nhích một bước nhỏ dọc theo con đường: một mét sang đông và một mét xuống nam. Ở $(\frac14;\frac34)$, mũi tên là $(281{,}25;\ 131{,}25)$. Một mét sang đông nâng ta lên khoảng $281$ mi-li-mét, một mét xuống nam hạ ta xuống khoảng $131$ mi-li-mét, tính chung lại thì lên được $150$. Viết bằng ký hiệu, đó là tích vô hướng của mũi tên với bước đi $(1;-1)$.

| Tại chỗ | mũi tên của độ cao là | nhích về đông nam thì |
|---|---:|---:|
| $(0;1)$ | $(300;0)$ | $+300$ mm |
| $(\frac14;\frac34)$ | $(281{,}25;\ 131{,}25)$ | $+150$ mm |
| $(\frac12;\frac12)$ | $(225;225)$ | $0$ |
| $(\frac34;\frac14)$ | $(131{,}25;\ 281{,}25)$ | $-150$ mm |
| $(1;0)$ | $(0;300)$ | $-300$ mm |

![Hình 4. Mũi tên của độ cao tại năm chỗ. Chỉ ở chỗ đặt ghế, mũi tên mới vuông góc với con đường.](figs/04-vi.svg)

Chừng nào bước nhích còn nâng ta lên thì cứ đi tới. Bước nhích hạ ta xuống thì phải quay lại. Ở chỗ cao nhất, bước nhích cho $0$, mà tích vô hướng bằng $0$ nghĩa là mũi tên vuông góc với con đường. Ở đó mặt núi vẫn dốc lên, $225$ mét mỗi ki-lô-mét về phía đông và cũng chừng ấy về phía bắc. Có điều nó dốc lên theo hướng rời hẳn con đường, mà lối ấy thì không được phép đi.

## Con đường cũng có mũi tên

Tổng $x+y$ cũng là một thứ độ cao. Tổng ấy bằng $0$ ở nhà gỗ, bằng $1$ trên con đường và bằng $2$ ở đỉnh núi. Thế thì con đường cũng là một đường mức, đường mức số $1$ trên một tấm ván nghiêng. Mũi tên của tấm ván này ở đâu cũng là $(1;1)$, và ở đâu cũng vuông góc với con đường. Ta sẽ gọi nó là mũi tên của con đường. Đó là mũi tên của quy định $x+y=1$, nó chỉ ngang qua đường chứ không cho biết người ta đi về phía nào.

Vậy ở chỗ đặt ghế có hai mũi tên cùng vuông góc với một con đường: $(225;225)$ của ngọn núi và $(1;1)$ của ràng buộc. Trên mặt bản đồ, qua mỗi chỗ chỉ kẻ được một đường thẳng vuông góc với con đường. Hai mũi tên đành cùng nằm trên đường thẳng ấy, và mũi tên này là một bội của mũi tên kia:

$$(225;225)=225\cdot(1;1)$$

Ở $(\frac14;\frac34)$ thì không có số nào làm được việc đó. Muốn biến $(1;1)$ thành $(281{,}25;\ 131{,}25)$, phải nhân với $281{,}25$ mà cũng phải nhân với $131{,}25$.

Nếu đường cong thì sao? Con đường thứ hai của bác sửa đường chạy thành vòng tròn trên một cái đèo rộng và thoải. Gọi $x$ và $y$ là số trăm mét tính từ giữa đèo. Con đường là $x^2+y^2=2$, và mặt đất cao hơn giữa đèo $x\cdot y$ mét. Vào lúc $t$, bác ở $(\sqrt2\cos t;\ \sqrt2\sin t)$. Độ cao của bác là $2\cos t\sin t$, tức là $\sin 2t$, một con sóng lên xuống giữa $-1$ và $1$. Đi một vòng thì gặp hai chỗ cao nhất, $(1;1)$ và $(-1;-1)$, cùng hai chỗ thấp nhất, $(1;-1)$ và $(-1;1)$.

Mũi tên của độ cao $xy$ là $(y;x)$, còn mũi tên của $x^2+y^2$ là $(2x;2y)$:

| Chỗ | Độ cao | Mũi tên của độ cao | Mũi tên của con đường | Cùng một đường thẳng? |
|---|---:|---:|---:|---|
| $(\sqrt2;0)$ | $0$ | $(0;\sqrt2)$ | $(2\sqrt2;0)$ | không, chỗ này còn lên nữa |
| $(1;1)$ | $1$ | $(1;1)$ | $(2;2)$ | có, với số $\frac12$ |
| $(-1;1)$ | $-1$ | $(1;-1)$ | $(-2;2)$ | có, với số $-\frac12$ |

![Hình 5. Con đường tròn trên đèo. Tại bốn chỗ nó chạm một đường mức, và ở đó hai mũi tên nằm trên cùng một đường thẳng.](figs/05-vi.svg)

Những chỗ thấp nhất cũng qua được bài thử này. Hai mũi tên chỉ cho biết tại đó đường không lên cũng không xuống. Chỗ ấy cao hay thấp thì chúng không nói.

## Bước chân cần những gì

Trên vòng tròn, ta có công thức cho biết vào lúc $t$ thì bác sửa đường ở đâu. Phần lớn các con đường không có công thức như thế. Nhưng ta không cần cả cuộc đi, chỉ cần một đoạn ngắn đi qua chỗ cao nhất. Tại chỗ ấy, độ cao phải có tốc độ thay đổi bằng $0$, nếu không thì một trong hai lối đi sẽ lên cao hơn. Mà tốc độ này là tích vô hướng của mũi tên với vận tốc, theo quy tắc dây chuyền ở Chương 5. Chỉ có điều người đi không được dừng chân ở đó. Khi đứng yên, vận tốc của bác là $(0;0)$, và tích vô hướng bằng $0$ ở bất cứ chỗ nào, tốt hay xấu, nên chẳng cho ta biết gì.

Chương 8 đã hứa cho ta một đoạn đường như thế. Ở chỗ mà mũi tên của ràng buộc khác $0$, con đường gần đó là một đường cong trơn: tính được số này theo số kia, dù không ai tìm ra công thức. Đó là định lý hàm ẩn. Ở đây ta dùng định lý ấy mà không chứng minh lại.

![Hình 6. Ba con đường trên cùng một sườn dốc, càng lên phía trên hình càng cao. Bên trái: đường cụt. Ở giữa: đường chạm rồi đi xuyên qua. Bên phải: đường chạm rồi quay lại.](figs/06-vi.svg)

Vẫn còn hai chuyện có thể hỏng. Nếu có cái cổng đóng đường ở $(\frac14;\frac34)$ và bác sửa đường đi từ $(0;1)$ tới, thì chỗ cao nhất bác tới được là cái cổng. Ở đó con đường cắt ngang đường mức, và mũi tên không vuông góc với con đường. Lý do là ở đầu đường chỉ có một lối đi, còn lập luận của ta cần cả hai lối.

Lại có con đường chạm đường mức rồi vẫn đi lên tiếp. Trên đường $y=x^3$, với mặt đất cao $y$, người đi ở độ cao $-\frac18$ khi $x=-\frac12$, ở $0$ khi $x=0$ và ở $\frac18$ khi $x=\frac12$. Tại $(0;0)$, con đường chạy cùng phương với đường mức $0$ trong một thoáng, rồi xuyên sang phía cao hơn. Vậy chạm chưa chứng minh được rằng chỗ ấy cao nhất. Nó chỉ cho ta một danh sách ngắn những chỗ cần xem.

Chừng đó đủ để đọc bất cứ bản đồ leo núi nào mà chẳng cần công thức nào. Đặt ngón tay lên đường mòn và đi theo. Khi đường mòn còn cắt ngang các đường mức thì nó còn lên hoặc còn xuống. Điểm cao nhất nằm ở đầu đường, ở một chỗ gãy góc, ở chỗ đường mòn chạm một đường mức, hoặc ở một chỗ mà chính mặt đất nằm ngang: cũng có lối mòn đi lên tận đỉnh núi.

## Con đường đã đi

![Hình 7. Từ tấm biển đồng đến hai mũi tên.](figs/07-vi.svg)

Cái ghế được bắt vít ở $(\frac12;\frac12)$, hơi nghiêng vì dốc. Bác sửa đường vừa đánh bóng tấm biển vừa hát.

::: {.verse}
**Cái ghế**

| Ngồi đây chén cứ nghiêng nghiêng,
| Trà trôi một phía, bánh riêng một bề.
| Núi còn lên nữa, cận kề,
| Hai bên, đường cứ đổ về dốc xuôi.
| Đi tìm khắp nẻo xa xôi,
| Cao hơn cái ghế, đường tôi không còn.
| Vặn thêm bốn vít cỏn con,
| Biển đồng yên chỗ trên hòn núi nghiêng.
:::

Oliver đọc lại trên bản đồ: mũi tên của ngọn núi bằng $225$ lần mũi tên của con đường. Cậu đã thử lại, con số đúng, nhưng cậu không nói được đó là số của cái gì. Nó không phải độ cao, vì ghế nằm ở $1475$ mét. Vậy hai trăm hai mươi lăm cái gì?

## Bí mật toán học

> **Cực trị có ràng buộc.** Gọi $S$ là tập các chỗ thỏa mãn $g(x;y)=c$. Hàm $f$ có cực đại địa phương trên $S$ tại $\mathbf a$ nếu $f(\mathbf x)\le f(\mathbf a)$ với mọi $\mathbf x$ thuộc $S$ ở gần $\mathbf a$. Đổi thành $\ge$ thì được cực tiểu địa phương.
>
> **Dọc theo một cuộc đi.** Gọi $\boldsymbol\gamma$ là một cuộc đi trong $S$ với $\boldsymbol\gamma(0)=\mathbf a$, xác định cả trước lẫn sau thời điểm $0$ và khả vi tại $0$. Nếu $f$ khả vi tại $\mathbf a$ và có cực trị địa phương trên $S$ ở đó thì
> $$\nabla f(\mathbf a)\cdot\boldsymbol\gamma'(0)=0.$$
>
> **Trong mặt phẳng.** Cho $f$ và $g$ có các đạo hàm riêng liên tục, và $\nabla g(\mathbf a)\neq\mathbf 0$. Nếu $f$ có cực trị địa phương trên $S$ tại $\mathbf a$ thì có một số $\lambda$ sao cho
> $$\nabla f(\mathbf a)=\lambda\,\nabla g(\mathbf a).$$

Cách đọc các ký hiệu: $\mathbf a$ và $\mathbf x$ là các vị trí, $f$ là độ cao, còn $g(x;y)=c$ là ràng buộc, chẳng hạn $x+y=1$. Chữ Hy Lạp $\boldsymbol\gamma$, đọc là "gam-ma", là cuộc đi, tức là một đường cong có tham số thời gian, và $\boldsymbol\gamma'(0)$ là vận tốc ở thời điểm $0$. Chữ $\lambda$, đọc là "lam-đa", là con số nằm giữa hai mũi tên, ở chỗ đặt ghế là $225$. "Địa phương" nghĩa là chỉ so với những chỗ gần đó. Một con đường có thể có nhiều cực đại địa phương cao thấp khác nhau, khi ấy phải đem chúng ra so với nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ràng buộc | Con đường bên cạnh đỉnh | Nói rõ được phép đứng ở đâu |
| Cực đại có ràng buộc | Cái ghế trên sườn dốc | Hỏi chỗ tốt nhất trong những chỗ được phép |
| Cắt ngang | Một trong hai lối đi lên | Biết chỗ này chưa phải chỗ cao nhất |
| Chạm | Con đường và đường mức cùng phương | Tìm ra những chỗ có thể là cao nhất |
| Hai mũi tên trên một đường thẳng | $(225;225)$ và $(1;1)$ | Viết việc chạm thành phương trình |
| Đường cụt, đường đi xuyên qua | Cái cổng, và $y=x^3$ | Biết khi nào bài thử chưa đủ |

## Thử nghĩ xem

1. Một con đường chạy theo $x-y=0$ trên bản đồ quanh nhà gỗ. Không kể hai đầu đường, những chỗ nào có thể là cao nhất hoặc thấp nhất? Hãy dùng các mũi tên.
2. Trên con đường tròn, tại $(\sqrt2;0)$, nhích một bước nhỏ ngược chiều kim đồng hồ thì được gì? Hãy dùng mũi tên $(0;\sqrt2)$.
3. Trên một bản đồ leo núi, đường mòn cắt đường mức $900$ mét, rồi về sau lại cắt chính đường mức ấy. Ở khoảng giữa, đường mòn không gãy góc, không cụt, không đi qua đỉnh, chỗ trũng hay đèo nào, và cũng không chạy dọc theo đường mức. Giữa hai lần cắt phải có gì?

::: {.answers}
**Lời giải.** 1. Mũi tên của $x-y$ là $(1;-1)$. Vậy phải có $300(1-x^2)=-300(1-y^2)$ với $y=x$, suy ra $1-x^2=0$. Hai chỗ cần tìm là $(1;1)$ và $(-1;-1)$, tức là đỉnh và chỗ trũng. Lần này chỗ cao nhất của con đường chính là đỉnh núi, và con số giữa hai mũi tên bằng $0$. 2. Ở đó con đường chạy thẳng về bắc, mà mũi tên $(0;\sqrt2)$ cũng chỉ về bắc. Độ cao tính bằng mét, khoảng cách tính bằng trăm mét, nên cứ một trăm mét đường thì lên được $\sqrt2\approx1{,}41$ mét. 3. Phải có một chỗ mà đường mòn chạm vào một đường mức: nó rời độ cao $900$ mét rồi trở về đúng độ cao ấy, nên dọc đường có một điểm cao nhất hoặc một điểm thấp nhất.
:::

## Ghi chú lịch sử

**Cuốn sách không có hình.** Năm 1788, Joseph-Louis Lagrange cho in ở Paris một cuốn sách về cơ học mà ông đã viết từ hồi còn ở Berlin. Trong lời báo trước ở đầu sách, ông nói rằng độc giả sẽ không tìm thấy một hình vẽ nào. Các phương pháp trong sách không cần dựng hình, không cần lập luận hình học hay cơ học, chỉ cần những phép tính đại số đi theo một trình tự đều đặn. Quy tắc về con số nằm giữa hai mũi tên có mặt trong cuốn sách ấy, dưới dạng một quy tắc tính toán. Ông không vẽ cảnh hai đường chạm nhau, nên truyện này vẽ thay ông, ở Hình 3.

*Nguồn: J.-L. Lagrange, "Méchanique analitique", Paris 1788, lời báo trước ở đầu sách, bản chụp tại archive.org; "Joseph-Louis Lagrange", MacTutor History of Mathematics Archive.*
