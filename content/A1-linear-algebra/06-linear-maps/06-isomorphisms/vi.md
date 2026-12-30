---
title: Phòng giữ áo của những đường cong
form: 2
quote: "Trời mưa, xin quý khách đứng dưới đường cong của mình. Ai đứng dưới tấm vé thì tự chịu ướt."
by: "Thông báo ở quầy gửi áo"
---

Phòng giữ áo phía sau gian sảnh nhận mọi thứ treo được lên móc, và tối hôm có buổi hòa nhạc thì người ta đem gửi toàn đường cong. Sau quầy, căn phòng cứ kéo dài mãi không hết, và đường cong $a+bx+cx^2$ nào cũng có sẵn một cái móc riêng, trên móc treo thêm một chiếc dự phòng cho hôm trở trời. Ông Edmund treo đồ khách gửi, rồi đưa cho mỗi người một tấm vé có ba con số. Giáo sư Abel gửi $2+3x+5x^2$ và nhận vé $(2,3,5)$. Bà khách đứng sau giáo sư gửi $1+4x^2$ và nhận vé $(1,0,4)$.

| Đường cong trên móc | Tấm vé |
|---|---|
| $2+3x+5x^2$ | $(2,3,5)$ |
| $1+4x^2$ | $(1,0,4)$ |
| $x$ | $(0,1,0)$ |
| đường nằm bẹp $0$ | $(0,0,0)$ |

Tan buổi hòa nhạc thì trời mưa, mà ngoài cửa chỉ còn một chiếc xe ngựa. Giáo sư và bà khách bàn nhau cùng che chung một đường cong mà về, tức là tổng của hai đường. Ông Edmund không buồn đứng dậy. Ông cộng hai tấm vé, $(2,3,5)+(1,0,4)=(3,3,9)$, sai Oliver đến chỗ cái móc mang số ấy, và Oliver ôm về chiếc dự phòng $3+3x+9x^2$. Đúng đường cong cần tìm, không sai một nếp gấp.

Một người chỉ nhìn vé thì làm sao biết các đường cong đang ra sao?

## Áo và vé

Đường cong không phải là một bộ ba con số. Đường cong thì vẽ ra được, trời mưa thì đứng nấp bên dưới được. Bộ số thì chẳng làm được việc nào. Nhưng ông Edmund chỉ cần cộng và kéo giãn, mà hai việc ấy thì làm với bộ số cũng xong. Ông cộng hai đường cong thì được đường cong có vé bằng tổng hai vé. Ông kéo một đường cong cao gấp đôi thì mọi con số trên vé cũng gấp đôi.

![Hình 1. Hai lối đi đến tổng. Có thể cộng hai đường cong rồi viết vé, hoặc cộng hai tấm vé rồi mới đi lấy đường cong.](figs/01-vi.svg)

Vậy việc phát vé là một cánh cổng tuyến tính, đi từ không gian các đường cong $a+bx+cx^2$ sang không gian $\mathbb R^3$ gồm các bộ ba số. Mà đây là một cánh cổng đặc biệt. Không có hai đường cong nào chung một vé, và vé nào cũng có đường cong của mình. Một cánh cổng như thế gọi là một **phép đẳng cấu**, và hai không gian mà giữa chúng có một phép đẳng cấu thì gọi là **đẳng cấu** với nhau. Ký hiệu là $\cong$. Với các đường cong trên móc và các bộ ba số, ta viết $\mathcal P_2\cong\mathbb R^3$. Số $2$ chỉ lũy thừa cao nhất của $x$.

::: {.verse}
**Phòng giữ áo**

| Áo treo trên móc từng hàng,
| Vé trong tay khách, rõ ràng số ghi.
| Mưa rơi, vé chẳng che gì,
| Cộng xong hai vé, cứ y số tìm.
| Tổng kia trên móc im lìm,
| Ông ngồi nguyên chỗ, lim dim gật đầu.
:::

Phép đẳng cấu còn dùng được theo chiều ngược lại, từ vé trở về đường cong, vì mỗi tấm vé thuộc về đúng một đường cong. Lối về này đương nhiên cũng tuyến tính, chẳng cần ai kiểm tra. Hãy nhìn lại tấm vé $(3,3,9)$. Đường cong nào mang vé này? Chính là tổng hai đường cong kia, vì lúc phát vé cổng đã tuyến tính rồi. Vậy ở lối về, tổng hai vé dẫn đến tổng hai đường cong. Với những tấm vé khác, và với phép kéo giãn, cũng thế.

## Ba người giữ áo vụng về

Tối thứ hai, ông Edmund bị cảm, và ba người khách ra đứng quầy giúp ông.

Người thứ nhất muốn tiết kiệm mực nên chỉ ghi số đầu và số cuối. Chẳng mấy chốc, $2+3x+5x^2$ và $2+8x+5x^2$ cùng có vé $(2,5)$, và hai ông khách giằng nhau một đường cong. Người thứ hai ghi thêm lên mỗi vé một con số thứ tư, lúc nào cũng là $0$, vì thấy như vậy đẹp hơn. Không ai nhận nhầm đường cong. Nhưng có một anh thích đùa cầm tấm vé $(1,1,1,7)$ đến quầy, và chẳng có cái móc nào ứng với vé ấy.

Người thứ ba là Oliver. Cậu lấy lập phương của số cuối, cho tấm vé trông oai hơn. Hai số khác nhau thì có lập phương khác nhau, và số nào cũng là lập phương của một số nào đó. Vậy mỗi đường cong có một vé, mỗi vé có một đường cong. "Thế này thì nhầm vào đâu được," cậu nói.

Rồi giáo sư và bà khách lại đến. Vé của họ là $(2,3,125)$ và $(1,0,64)$. Oliver cộng lại thành $(3,3,189)$ và đi lấy đường cong ứng với vé ấy. Nhưng tổng của hai đường cong có số cuối là $9$, mà $9^3$ là $729$. Hai người ra về dưới một đường cong quá bẹt, và cả hai cùng ướt.

![Hình 2. Ba kiểu giữ áo vụng về: hai đường cong chung một vé, vé không có đường cong, và những tấm vé cộng lại thì sai.](figs/02-vi.svg)

Vậy cần có đủ ba điều. Cổng phải tuyến tính, nếu không thì cộng vé sẽ sai. Cổng không được làm mất gì, tức là hạt nhân chỉ có vector $\mathbf 0$. Và cổng không được bỏ sót gì, tức là phải tới được mọi tấm vé trong không gian đích.

## Có bao nhiêu thế giới?

Trần của phòng giữ áo là một mặt phẳng nghiêng, gồm mọi mũi tên có $z=x+y$, chẳng hạn mũi tên $(1,2,3)$. Vé của mũi tên này có cần ba con số không? Hai là đủ, vì số thứ ba tính ra được: $(x,y)$ ứng với $(x,y,x+y)$. Vậy mặt trần nghiêng ấy đẳng cấu với $\mathbb R^2$. Nhìn xuống sàn là đọc được vé. Đó là chỗ nằm thẳng dưới đầu mũi tên, hoặc thẳng phía trên nếu mũi tên chúc xuống dưới sàn.

![Hình 3. Mặt phẳng nghiêng và sàn nhà. Ngay dưới mũi tên (1, 2, 3) là tấm vé của nó, mũi tên (1, 2).](figs/03-vi.svg)

Nhưng mặt phẳng này không phải là $\mathbb R^2$. Mỗi mũi tên ở đây là một bộ ba số, chếch lên giữa phòng, và phần lớn dài hơn mũi tên ghi trên vé. Tấm vé không biết gì về độ dài. Đẳng cấu chỉ chuyển sang bên kia những gì liên quan đến cộng và kéo giãn, cùng những gì suy ra từ đó. Mọi thứ khác ở lại trên móc.

Khi nào thì giữa hai không gian có thể phát vé kiểu ấy? Nếu cả hai có số chiều hữu hạn, câu trả lời ngắn đến mức khắc vừa một tấm biển treo cửa: khi và chỉ khi **số chiều bằng nhau**.

Sổ cái cho thấy số chiều buộc phải bằng nhau. Trong các hướng đi vào không hướng nào biến mất, và ở phía bên kia hướng nào cũng có mặt. Vậy $\dim V=0+\dim W$. Ngược lại, nếu số chiều bằng nhau thì lúc nào cũng đặt làm được một cánh cổng: vector thứ nhất của một cơ sở bên này tới vector thứ nhất của một cơ sở bên kia, vector thứ hai tới vector thứ hai, cứ thế tiếp tục. Vector nào ở bên kia cũng ghép được từ cơ sở bên ấy. Đem cơ sở bên này ghép đúng như vậy thì được một vector đi tới đúng chỗ ấy. Vậy không chỗ nào bị bỏ sót, và hạng là $\dim W$. Khi ấy sổ cái cho biết số khuyết là $\dim V-\dim W=0$, nên cũng không mất gì.

| Thế giới | Một thứ ở trong đó | Vé của nó |
|---|---|---|
| Bộ bốn con số | $(5,0,2,7)$ | $(5,0,2,7)$ |
| Đường cong bậc không quá $3$ | $5+2x^2+7x^3$ | $(5,0,2,7)$ |
| Ma trận $2$ hàng, $2$ cột | $\begin{pmatrix}5&0\\2&7\end{pmatrix}$ | $(5,0,2,7)$ |
| Sổ tiền có bốn mục, được phép ghi nợ | $5$, $0$, $2$ và $7$ xu | $(5,0,2,7)$ |

![Hình 4. Bốn thế giới có số chiều 4 cùng đến một quầy. Cả bốn thứ nhận cùng một tấm vé.](figs/04-vi.svg)

Với mỗi số chiều hữu hạn, nhìn từ quầy giữ áo thì chỉ có một không gian mà thôi, và $\mathbb R^n$ là quyển vé của không gian ấy.

Vì vậy ta học tính với các bộ số, rồi ở đâu cũng tính được. Trong ba đường cong $1+2x$, $x+x^2$ và $1+3x+x^2$, có đường nào ghép được từ hai đường kia không? Hãy nhìn vé: $(1,2,0)$, $(0,1,1)$ và $(1,3,1)$. Vé thứ ba là tổng của hai vé đầu, vậy với các đường cong cũng thế.

Chẳng có cách phát vé nào là độc nhất. Một người giữ áo khác có thể bắt đầu từ $x^2$ và ghi $(5,3,2)$ cho đường cong của giáo sư. Mỗi cơ sở cho một kiểu vé, kiểu nào cũng dùng được. Chỉ đừng đổi kiểu giữa buổi tối, kẻo vé cũ dẫn đến nhầm móc.

## Bảy quả chuông chung một dây

Phép đẳng cấu từ $\mathbb R^n$ đến chính nó có một ma trận vuông. Với những ma trận như thế, ông Edmund treo bảy quả chuông phía trên quầy. Cả bảy buộc chung một sợi dây, nên hoặc cùng reo, hoặc cùng im.

| Chuông | Nói gì về ma trận $A$ có $n$ hàng, $n$ cột |
|---|---|
| 1 | Cánh cổng là một phép đẳng cấu |
| 2 | Có ma trận nghịch đảo $A^{-1}$ |
| 3 | Chỉ có vector $\mathbf 0$ là biến mất |
| 4 | Không cột nào ghép được từ các cột còn lại |
| 5 | Ghép các cột lại thì tới được mọi chỗ |
| 6 | Hạng bằng $n$ |
| 7 | Với mỗi $\mathbf b$, phương trình $A\mathbf x=\mathbf b$ có đúng một nghiệm |

Vì sao chúng cùng reo? Thứ đi ra khỏi cổng bao giờ cũng ghép từ các cột, còn mũi tên đi vào thì cho biết lấy mỗi cột mấy lần. Giả sử có một mũi tên khác $\mathbf 0$ mà biến mất. Thế là ghép các cột lại thì ra $\mathbf 0$, dù các số đem ghép không cùng bằng $0$, và khi ấy có một cột ghép được từ những cột kia: từ $2\,\mathbf a+3\,\mathbf b=\mathbf 0$ suy ra $\mathbf b=-\frac23\,\mathbf a$. Đi ngược lại cũng được. Vậy chuông 3 và chuông 4 nói cùng một điều.

Chuông 5 và chuông 6 cũng là một cặp. Mọi thứ ghép được từ các cột hợp lại thành ảnh, và ảnh phủ kín mọi chỗ khi và chỉ khi có đủ $n$ hướng, nghĩa là hạng bằng $n$.

Sợi dây nối hai cặp ấy là quyển sổ cái, $n=\text{số khuyết}+\text{hạng}$: số khuyết là $0$ khi và chỉ khi hạng là $n$. Lúc đó cổng không làm mất gì và không bỏ sót gì, ấy là chuông 1. Có lối về, ấy là chuông 2. Mỗi $\mathbf b$ được tới đúng một lần, ấy là chuông 7. Nếu hạng nhỏ hơn $n$ thì có thứ biến mất, có chỗ bị bỏ sót, và cả bảy cùng im. Vậy chỉ cần thử một quả chuông, quả nào dễ với tới nhất thì thử.

Ma trận $\begin{pmatrix}1&3\\2&1\end{pmatrix}$ làm cả bảy cùng reo. Hai cột không nằm trên một đường thẳng, đó là chuông số 4. Cổng bên cửa sổ, $\begin{pmatrix}1&1\\2&2\end{pmatrix}$, có hai cột bằng nhau, và không quả chuông nào nhúc nhích.

![Hình 5. Bảy quả chuông, và sợi dây màu cam buộc chúng với nhau. Kéo một quả là nghe cả bảy.](figs/05-vi.svg)

Bảy quả chuông chỉ buộc chung dây khi số hướng đi vào bằng số hướng của phía bên kia, và số hướng là hữu hạn. Nếu ma trận không vuông, có thể vài quả reo mà các quả khác im. Hàng người không có cuối, nơi ai cũng lùi một chỗ, cũng không mất người nào mà đầu hàng vẫn còn một chỗ trống.

## Con đường đã đi

![Hình 6. Từ những chiếc áo đến bảy quả chuông.](figs/06-vi.svg)

Ông Edmund ngồi yên trên ghế được là vì vé cộng với nhau đúng như đường cong cộng với nhau. Ông làm gì với vé thì điều ấy cũng xảy ra với đường cong, miễn là chỉ cộng và kéo giãn.

::: {.verse}
**Bảy quả chuông**

| Bảy quả chuông treo cao,
| Chung một sợi dây thừng.
| Kéo dây của quả nào,
| Cả bảy cùng vang lừng.
|
| Một quả mà nín lặng
| Thì cả bảy cùng im.
| Ma trận mà không vuông
| Thì dây đâu mà tìm.
:::

Khuya rồi mà cô bé Alice còn ngồi ở quầy, nghĩ về Làng Mái Đỏ, về tháp chuông và con ngõ ngoằn ngoèo. Mỗi góc nhà là một vị trí, mà vị trí là một bộ số. Nếu đường cong treo được lên móc và sắp đặt được bằng vé, thì khi nắm trong tay mọi tấm vé của cả một ngôi làng, ta có thể làm những gì?

## Bí mật toán học

> **Đẳng cấu.** Ánh xạ tuyến tính $T:V\to W$ là một phép đẳng cấu nếu $T$ vừa đơn ánh vừa toàn ánh. Khi đó có ánh xạ ngược $T^{-1}:W\to V$, và $T^{-1}$ cũng tuyến tính. Nếu có một ánh xạ như thế thì $V$ và $W$ đẳng cấu với nhau, viết là $V\cong W$.
>
> **Một con số quyết định.** Hai không gian vector có số chiều hữu hạn đẳng cấu với nhau khi và chỉ khi $\dim V=\dim W$. Nói riêng, mọi không gian $n$ chiều đều đẳng cấu với $\mathbb R^n$: chọn một cơ sở, rồi đưa mỗi vector tới bộ tọa độ của vector ấy.
>
> **Ma trận vuông.** Với ma trận $A$ cỡ $n\times n$, các điều sau tương đương: $A$ khả nghịch; $A\mathbf x=\mathbf 0$ chỉ khi $\mathbf x=\mathbf 0$; các cột độc lập tuyến tính; các cột sinh ra $\mathbb R^n$; hạng bằng $n$; $A\mathbf x=\mathbf b$ có đúng một nghiệm với mỗi $\mathbf b$.

Trong khung có sáu điều mà ông Edmund có bảy quả chuông, vì "khả nghịch" là chuông 1 và chuông 2 gộp lại. Đơn ánh nghĩa là hai thứ khác nhau không bao giờ ra cùng một kết quả. Toàn ánh nghĩa là mọi thứ trong $W$ đều đi ra được. Các cột độc lập tuyến tính nếu không cột nào ghép được từ các cột còn lại, và chúng sinh ra không gian nếu mọi vector đều ghép được từ chúng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phép đẳng cấu | Đường cong trên móc, và những tấm vé cộng với nhau y như thế | Làm việc trong thế giới dễ hơn |
| Đơn ánh | Không có hai đường cong chung một vé | Không mất gì |
| Toàn ánh | Vé nào cũng có đường cong của mình | Không sót gì |
| Lối về | Từ tấm vé trở lại cái móc | Mang câu trả lời về nhà |
| Số chiều bằng nhau | Một quầy cho bốn thế giới | Biết ngay hai không gian có đẳng cấu hay không |
| Ma trận vuông | Bảy quả chuông chung một dây | Thử một câu mà biết cả bảy |

## Thử nghĩ xem

1. Trong các không gian sau, những không gian nào đẳng cấu với nhau: $\mathbb R^6$, các đường cong bậc không quá $5$, các đường cong bậc không quá $6$, các ma trận $2$ hàng $3$ cột?
2. Cổng $(x,y)\mapsto(x+y,\ x-y)$ là một phép đẳng cấu của mặt phẳng. Lối về là cổng nào?
3. Cổng $(x,y)\mapsto(x,y,0)$ không làm mất gì. Vì sao đó không phải là phép đẳng cấu từ $\mathbb R^2$ đến $\mathbb R^3$? Phải lấy không gian đích nào thì mới được một phép đẳng cấu?

::: {.answers}
**Lời giải.** 1. Số chiều lần lượt là $6$, $6$, $7$ và $6$. Đường cong bậc không quá $5$ cần sáu con số, vì phải tính cả số đứng trước $x^0=1$. Vậy tất cả đẳng cấu với nhau, trừ các đường cong bậc không quá $6$. 2. Nếu đi ra là $(a,b)$ thì $a+b=2x$ và $a-b=2y$. Vậy lối về là $(a,b)\mapsto\left(\frac{a+b}{2},\frac{a-b}{2}\right)$. Chẳng hạn $(3,2)$ tới $(5,1)$, rồi từ đó trở lại $(3,2)$. 3. Cổng ấy bỏ sót mọi thứ không nằm trên sàn, chẳng hạn $(0,0,1)$. Nếu không gian đích chỉ là mặt sàn, tức là mặt phẳng $z=0$, thì không còn gì bị sót, và ta có một phép đẳng cấu.
:::

## Ghi chú lịch sử

**Những tinh thể cùng một dạng.** Eilhard Mitscherlich học tiếng Ba Tư và muốn đi Ba Tư cùng một đoàn sứ của Napoléon. Biến cố năm 1814 làm chuyến đi ấy tan vỡ. Ông bèn học y, vì thầy thuốc được đi lại tự do ở phương Đông. Nhưng trong lúc học y, ông mê luôn môn hóa học. Tại Berlin, ông nhận thấy một số muối phosphat và arsenat kết tinh theo cùng một dạng, dù chứa những nguyên tố khác nhau. Tháng 12 năm 1819, ông trình bày lý thuyết về hiện tượng đồng hình trước Viện Hàn lâm Berlin. Trong nhiều thứ tiếng, "đồng hình" và "đẳng cấu" là cùng một từ, ghép từ hai chữ Hy Lạp nghĩa là "bằng nhau" và "hình dạng".

*Nguồn: mục từ "Mitscherlich, Eilhardt", Bách khoa toàn thư Britannica, bản in lần thứ 11, tập 18, 1911.*

**Hai chiếc áo chung một vé.** Từ này thoạt đầu dùng cho tinh thể. Khi các nhà toán học dùng đến nó, nghĩa của nó chưa phải là nghĩa ngày nay. Năm 1870, Camille Jordan gọi một nhóm là đẳng cấu với một nhóm khác nếu các tích khớp với nhau, và ông cho phép nhiều phần tử của nhóm này ứng với cùng một phần tử của nhóm kia. Trong phòng giữ áo của ông, hai chiếc áo có thể treo chung một vé. Ngày nay từ này chặt chẽ hơn: mỗi chiếc áo đúng một vé, mỗi vé đúng một chiếc áo.

*Nguồn: Jeff Miller và các cộng tác viên, "Những lần dùng sớm nhất của một số từ toán học (I)", kho tư liệu lịch sử toán học MacTutor.*
