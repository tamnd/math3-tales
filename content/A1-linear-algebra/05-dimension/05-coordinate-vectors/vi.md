---
title: Một ngôi nhà, hai địa chỉ
form: 2
quote: "Địa chỉ thì đúng rồi đấy bác ạ. Chỉ thiếu mỗi cái cửa xanh."
by: "Con ngỗng dưới ao, nói với bác Thomas"
---

Trên gói hàng có hai địa chỉ, vì Oliver viết một cái, Alice viết một cái, và chẳng ai chịu để cái của mình bị gạch đi. Nét chữ tròn vo của Oliver ghi "4, 1". Bên dưới, nét chữ nhỏ của Alice ghi "2, 1". Người nhận là ông chủ tủ chổi, nhà có cửa màu xanh.

Bác đưa thư Thomas mang gói hàng đi suốt buổi sáng. Theo bác, mỗi ngôi nhà có một con số cũng như mỗi người có một cái mũi, đã có đến hai thì phải có một cái giả. Bác quyết tìm cho ra cái giả ấy. Bác tra tấm bản đồ ở bưu điện, tìm chỗ có hai số 2 và 1, đi đến nơi, và thấy trước mặt là một cái ao, trong ao có một con ngỗng. Thế là rõ, bác nghĩ. Alice viết sai.

Bác tra tiếp 4 và 1, và đúng là gặp cánh cửa xanh. Nhưng cạnh chuông có một tấm biển tráng men đã treo ở đó sáu mươi năm, chữ số trắng rành rành: 2, 1. Làm sao cả hai địa chỉ cùng đúng được?

## Thị trấn có hai tấm bản đồ

Thị trấn này được xây hai lần. Lần đầu là một ông công tước mê đường thẳng. Từ tòa thị chính, phố của ông chạy sang đông và lên bắc, còn bản đồ của ông thì ghi phải đi mấy dãy nhà sang đông, mấy dãy nhà lên bắc. Về sau dân chài đến, họ cần ra bến cảng cho nhanh. Họ mở những con phố chạy chéo và vẽ một tấm bản đồ riêng.

![Hình 1. Một thị trấn và một cánh cửa xanh. Đi theo phố của công tước thì hết 4 dãy nhà rồi 1 dãy nhà. Đi theo phố của dân chài thì hết 2 dãy nhà rồi 1 dãy nhà.](figs/01-vi.svg)

Đi hết một dãy nhà trên phố chéo thứ nhất, phố Cá Trích, thì theo cách nói của công tước là sang đông một, lên bắc một. Đi hết một dãy nhà trên phố chéo thứ hai, phố Dây Chão, là sang đông hai, xuống nam một. Viết thành vector:

$$\mathbf c_1=(1,1),\qquad \mathbf c_2=(2,-1)$$

Bây giờ ta xuất phát từ tòa thị chính và đi theo địa chỉ của Alice: hai dãy nhà phố Cá Trích, rồi một dãy nhà phố Dây Chão. Ta được $2(1,1)+1(2,-1)=(4,1)$. Trước mặt là cánh cửa xanh. Alice có lần đi ngang và chép địa chỉ từ tấm biển tráng men, Oliver chép từ bản đồ bưu điện, và hai địa chỉ dẫn đến cùng một cái chuông.

| Bản đồ | Phố thứ nhất | Phố thứ hai | Địa chỉ của cánh cửa xanh |
|---|---|---|---|
| Của công tước | $\mathbf e_1=(1,0)$ | $\mathbf e_2=(0,1)$ | $4$ và $1$ |
| Của dân chài | $\mathbf c_1=(1,1)$ | $\mathbf c_2=(2,-1)$ | $2$ và $1$ |

## Ngôi nhà và những con số

Địa chỉ là một lời chỉ đường: đi mấy dãy nhà theo phố này, mấy dãy nhà theo phố kia. Đổi phố thì lời chỉ đường đổi theo, còn ngôi nhà vẫn đứng yên.

Hai con phố của một tấm bản đồ là một **cơ sở** của thị trấn. Đi theo chúng thì đến được mọi chỗ, và đến mỗi chỗ chỉ có một công thức. Các hệ số trong công thức ấy là **tọa độ** của chỗ đó trong cơ sở đang dùng. Gọi $\mathbf x$ là vector của cánh cửa xanh và $\mathcal C=(\mathbf c_1,\mathbf c_2)$ là cơ sở của dân chài, ta viết

$$[\mathbf x]_{\mathcal C}=\begin{pmatrix}2\\1\end{pmatrix}$$

Dấu ngoặc vuông nghĩa là "địa chỉ của", chữ $\mathcal C$ ở dưới cho biết theo tấm bản đồ nào. Bộ số viết dọc hay viết ngang thì cũng là một. Trên bản đồ của công tước, địa chỉ của một vector chính là các con số của vector ấy, vì thế ta viết được $\mathbf x=(4,1)$ mà không cần nhắc đến phố nào. Còn ai chỉ viết $(2,1)$ mà nghĩ đến bản đồ của dân chài là đã bỏ mất đúng điều bác Thomas cần biết.

::: {.verse}
**Cánh cửa xanh**

| Một nhà, hai địa chỉ,
| Bác Thomas cau mày:
| "Phải có một cái giả!"
| Và bác đi suốt ngày.
|
| Hỏi thăm một con ngỗng,
| Ngỗng nhìn, cứ làm thinh.
| Bác nghĩ: "Đều đúng cả
| Thì số cũng linh tinh!"
|
| Nhà vẫn y chỗ cũ,
| Chẳng dời đi phân nào.
| Trước cửa xanh, khói bếp
| Vẫn thong thả lên cao.
:::

## Tìm địa chỉ bằng cách nào

Bác Thomas còn nhiều gói hàng nữa, gói nào cũng ghi số của công tước, trong khi mấy ông chài già chỉ đọc được số của mình. Bác đành phải học cách đổi. Từ bản đồ phố chéo sang bản đồ phố thẳng thì dễ, cứ đi là đến. Chiều ngược lại thì phải giải bài toán. Hai số $a$ và $b$ nào dẫn đến $(4,1)$?

$$a\begin{pmatrix}1\\1\end{pmatrix}+b\begin{pmatrix}2\\-1\end{pmatrix}=\begin{pmatrix}4\\1\end{pmatrix}\qquad\text{tức là}\qquad\begin{aligned}a+2b&=4\\a-b&=1\end{aligned}$$

Lấy phương trình trên trừ phương trình dưới, còn $3b=3$. Vậy $b=1$, suy ra $a=2$. Hai phố là một cơ sở, nên hệ như thế này luôn có nghiệm và không bao giờ có hai nghiệm.

Bác Thomas nghĩ dùng thước kẻ thì nhanh hơn. Từ ngôi nhà, bác kẻ một đường vuông góc xuống phố Cá Trích, y như vẫn làm trên bản đồ của công tước, và bác đọc được $2\tfrac12$ chứ không phải $2$.

![Hình 2. Đường kẻ về phố thứ nhất phải song song với phố thứ hai, khi ấy nó gặp số 2. Đường kẻ vuông góc gặp số hai rưỡi, và đó không phải là địa chỉ.](figs/02-vi.svg)

Trên bản đồ của công tước, kẻ vuông góc là đúng, chỉ vì các phố ở đó cắt nhau vuông góc. Nói chung, từ ngôi nhà phải lùi về dọc theo phố *kia*, vì lúc đến người ta đã đi bằng đường ấy.

Thứ tự cũng quan trọng. Có người đọc địa chỉ của dân chài thành $1$ và $2$, đáng lẽ là $2$ và $1$. Một dãy nhà phố Cá Trích với hai dãy nhà phố Dây Chão thì ra $(5,-1)$, giữa bến cảng. Vì vậy, khi dùng để ghi địa chỉ, cơ sở phải là một danh sách có thứ tự: phố nào trước, phố nào sau.

## Bản đồ nào cũng cộng được

Từ cánh cửa xanh bác Thomas đi tiếp đến trường học, cách đó ba dãy nhà về phía đông. Công tước tính $(4,1)+(3,0)=(7,1)$. Còn dân chài thì sao?

| Quãng đường | Số của công tước | Số của dân chài |
|---|---|---|
| Tòa thị chính đến cửa xanh | $(4,1)$ | $(2,1)$ |
| Từ đó đến trường học | $(3,0)$ | $(1,1)$ |
| Cả hai quãng | $(7,1)$ | $(3,2)$ |

Dân chài cũng cộng, và cũng đến đúng trường học. Phải thế thôi. Quãng đầu là $2\mathbf c_1+\mathbf c_2$, quãng sau là $\mathbf c_1+\mathbf c_2$, gộp lại được $3\mathbf c_1+2\mathbf c_2$, vì các dãy nhà trên cùng một phố thì đếm chung được.

![Hình 3. Hai quãng đường trên cả hai bản đồ. Đường gạch đứt cũng đi từng ấy dãy nhà nhưng theo thứ tự khác, hết phố Cá Trích rồi mới sang phố Dây Chão, và vẫn đến trường học.](figs/03-vi.svg)

Tương tự, đi một quãng dài gấp đôi thì các con số cũng gấp đôi.

Từ đây suy ra một điều lớn. Chọn xong một cơ sở có $n$ vector thì mỗi vector thành một bộ $n$ số. Bộ số nói trọn quãng đường, nên cùng một bộ số thì đến cùng một chỗ. Cộng hai vector là cộng hai bộ số, nhân vector với một số là nhân bộ số với số ấy. Muốn biết các vector có độc lập không, chúng sinh ra những gì, ta cứ hỏi các bộ số. Chỉ có độ dài và góc vuông là không chuyển sang được, như bác Thomas đã thấy với cái thước kẻ. Một không gian $n$ chiều có thể gồm những quãng đường, những bức ảnh hay những đa thức, mà vẫn tính toán được như trong $\mathbb R^n$.

## Một đa thức, ba địa chỉ

Lấy đa thức $p=3+2x+x^2$. Nó ở trong không gian $\mathcal P_2$ có số chiều $3$, nên địa chỉ của nó gồm ba số. Theo tấm bản đồ quen dùng, cơ sở $1,x,x^2$, địa chỉ là $(3,2,1)$.

Ta đổi sang cơ sở $1$, $x+1$, $(x+1)^2$. Vì $(x+1)^2=x^2+2x+1$ nên $p=2+(x+1)^2$, và địa chỉ bây giờ là $(2,0,1)$. Đa thức vẫn là đa thức ấy, nhưng địa chỉ này nói ra một điều mà địa chỉ trước giữ kín. Bình phương không bao giờ nhỏ hơn $0$, vậy $p$ không bao giờ nhỏ hơn $2$, và nó bằng đúng $2$ khi $x=-1$.

![Hình 4. Đa thức có ba địa chỉ. Điểm thấp nhất ở x = -1, tại đó giá trị là 2. Tại 0, 1 và 2 các giá trị là 3, 6 và 11.](figs/04-vi.svg)

Tấm bản đồ thứ ba có những con phố khá lạ. Ba đa thức của cơ sở là $\ell_0,\ell_1,\ell_2$. Mỗi đa thức có giá trị $1$ tại một trong ba chỗ $0,1,2$ và giá trị $0$ tại hai chỗ còn lại.

![Hình 5. Ba đa thức của cơ sở thứ ba. Tại mỗi chỗ 0, 1 và 2, một đa thức có giá trị 1, hai đa thức kia có giá trị 0.](figs/05-vi.svg)

Đó là $\ell_0=\tfrac12(x-1)(x-2)$, $\ell_1=x(2-x)$ và $\ell_2=\tfrac12x(x-1)$. Tại $x=0$ chỉ mình $\ell_0$ lên tiếng, nên ở đó giá trị của một tổ hợp bằng đúng hệ số của $\ell_0$. Tại $1$ và tại $2$ cũng vậy. Muốn tổ hợp bằng $0$ ở mọi chỗ thì cả ba hệ số phải bằng $0$. Vậy ba đa thức này độc lập, mà trong không gian có số chiều $3$ thì như thế đã đủ là cơ sở. Địa chỉ của $p$ gồm chính ba giá trị của nó, $(3,6,11)$.

| Cơ sở của $\mathcal P_2$ | Địa chỉ của $3+2x+x^2$ | Nhìn vào thấy ngay |
|---|---|---|
| $1,\ x,\ x^2$ | $(3,2,1)$ | Giá trị tại $0$, và đường cong ở đó dốc đến đâu |
| $1,\ x+1,\ (x+1)^2$ | $(2,0,1)$ | Giá trị nhỏ nhất, và nó ở đâu |
| $\ell_0,\ \ell_1,\ \ell_2$ | $(3,6,11)$ | Giá trị tại $0$, $1$ và $2$ |

Cơ sở thứ ba rất tiện cho những người đo đạc. Có người đọc nhiệt kế lúc mười hai giờ, một giờ và hai giờ, rồi muốn vẽ một đường cong đi qua ba điểm. Dùng cơ sở này thì không phải giải gì cả, ba số chỉ của nhiệt kế chính là ba hệ số. Không có cơ sở nào tốt cho mọi việc. Người ta chọn tấm bản đồ nào làm cho câu hỏi dễ trả lời hơn.

## Thừa phố, thiếu phố

Tại sao các phố phải là một cơ sở? Hội đồng thị trấn muốn công bằng với mọi người, bèn đề nghị in một tấm bản đồ ba phố: hai phố của công tước và phố Cá Trích. Khi đó cánh cửa xanh là $4\mathbf e_1+\mathbf e_2$, mà cũng là $3\mathbf e_1+\mathbf c_1$. Bác Thomas lại cầm một gói hàng hai địa chỉ, lần này ngay trên cùng một tấm bản đồ. Còn nếu bản đồ chỉ có phố Cá Trích thì cánh cửa xanh không có địa chỉ nào cả. Các phố độc lập thì không chỗ nào có hai địa chỉ. Các phố sinh ra cả thị trấn thì không chỗ nào thiếu địa chỉ.

## Con đường đã đi

![Hình 6. Một vector, một cơ sở, và bộ số ứng với cả hai.](figs/06-vi.svg)

Từ hôm ấy, trên gói hàng nào bác Thomas cũng ghi thêm tên tấm bản đồ. Tấm biển tráng men đúng, bản đồ bưu điện cũng đúng. Chỉ có câu hỏi "Nhà này số mấy?" là sai, vì hỏi thế thì chẳng biết theo bản đồ nào.

::: {.verse}
**Lời dặn người viết thư**

| Số suông thì chẳng nên câu,
| Phải xem phố trước, phố sau là gì.
| Theo từng phố một mà đi,
| Qua bao nhiêu dãy thì ghi thành hàng.
| Bản đồ có đổi sang trang,
| Số thay, nhà vẫn đàng hoàng đứng yên.
| Hai đường cộng lại làm nên
| Một đường, thì số hai bên cộng vào.
:::

Món cuối cùng trên xe hàng chiều hôm đó là một thùng gỗ nặng gửi cho trường. Trong thùng là một cỗ máy có ba cần gạt và hai mặt đồng hồ, trên nắp có một bảng số hai hàng ba cột. Ba số đi vào ở cần gạt, hai số đi ra ở mặt đồng hồ. Đưa một bộ số vào, bảng số ấy làm gì với chúng?

## Bí mật toán học

> **Tọa độ.** Cho $\mathcal B=(\mathbf b_1,\dots,\mathbf b_n)$ là một cơ sở có thứ tự của $V$. Mỗi $\mathbf v$ trong $V$ viết được thành $\mathbf v=c_1\mathbf b_1+\dots+c_n\mathbf b_n$ với đúng một bộ hệ số, và
>
> $$[\mathbf v]_{\mathcal B}=\begin{pmatrix}c_1\\\vdots\\c_n\end{pmatrix}$$
>
> gọi là **vector tọa độ** của $\mathbf v$ trong cơ sở $\mathcal B$.
>
> **Định lý.** $[\mathbf v+\mathbf w]_{\mathcal B}=[\mathbf v]_{\mathcal B}+[\mathbf w]_{\mathcal B}$ và $[c\,\mathbf v]_{\mathcal B}=c\,[\mathbf v]_{\mathcal B}$. Mỗi bộ số trong $\mathbb R^n$ là vector tọa độ của đúng một $\mathbf v$.
>
> Nếu $V=\mathbb R^n$ và $B$ là ma trận có các cột $\mathbf b_1,\dots,\mathbf b_n$ thì $B\,[\mathbf v]_{\mathcal B}=\mathbf v$.

Ký hiệu $[\mathbf v]_{\mathcal B}$ đọc là "tọa độ của $\mathbf v$ trong cơ sở $\mathcal B$". Công thức cuối chính là hệ phương trình mà bác Thomas phải giải: vế phải là vector đã biết, còn địa chỉ là ẩn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tọa độ | Mấy dãy nhà phố này, mấy dãy nhà phố kia | Đổi một vector thành các con số |
| Đổi cơ sở | Một cánh cửa xanh trên hai tấm bản đồ | Đổi con số mà không đổi vector |
| Giải để tìm tọa độ | Từ ngôi nhà lùi về dọc theo phố kia | Tìm địa chỉ trên bản đồ phố chéo |
| Thứ tự | Bến cảng, nơi $2,1$ bị đọc thành $1,2$ | Nói rõ vector nào đứng trước |
| Tổng vẫn là tổng | Hai quãng đường, bản đồ nào cũng cộng được | Tính trong mọi không gian như trong $\mathbb R^n$ |
| Cơ sở hợp việc | Ba số chỉ của nhiệt kế đã là ba hệ số | Làm cho câu hỏi dễ trả lời hơn |

## Thử nghĩ xem

1. Trên bản đồ của dân chài có ngôi nhà ghi $(3,-1)$. Trên bản đồ của công tước, nhà ấy ở đâu?
2. Trên bản đồ của công tước có ngôi nhà ghi $(0,3)$. Dân chài ghi thế nào?
3. Vector nào có tọa độ như nhau trong mọi cơ sở?

::: {.answers}
**Lời giải.** 1. Ở $3(1,1)-(2,-1)=(1,4)$. 2. Từ $a+2b=0$ và $a-b=3$ ta có $3b=-3$, vậy $b=-1$ và $a=2$. Họ ghi $(2,-1)$. 3. Vector $\mathbf 0$. Muốn đến đó thì đừng đi đâu cả, nên trên bản đồ nào mọi hệ số cũng bằng $0$.
:::

## Ghi chú lịch sử

**Cái tên đến sau.** Nhắc đến tọa độ, người ta thường nhắc đến René Descartes, nhưng ông không dùng từ này. Người đưa từ "coordinate" vào toán học là Gottfried Wilhelm Leibniz. Từ ấy có trong một bài ông in năm 1692, và về sau người ta còn tìm thấy nó trong một bản thảo của ông từ năm 1673. Gần hai thế kỷ sau bản thảo ấy, Hermann Grassmann đi tiếp đến đúng câu hỏi làm bác Thomas vất vả. Ông tìm ra công thức cho biết tọa độ thay đổi thế nào khi đổi từ cơ sở này sang cơ sở khác. Đó là công thức dành cho một ngôi nhà có hai địa chỉ.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", mục C, và "Hermann Grassmann", MacTutor.*
