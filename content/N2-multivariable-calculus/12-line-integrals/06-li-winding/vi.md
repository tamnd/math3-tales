---
title: Sợi dây quấn quanh cột
form: 2
quote: "Hôm nay ông ấy bỏ tôi đi ba lần, lần nào cũng đi thành vòng tròn."
by: "Cây cột"
---

Thứ đầu tiên Alice để ý là ống tay áo. Gần như chẳng còn tay áo nữa.

Ăn sáng xong, giáo sư Abel mặc chiếc áo len xanh, cầm một quyển sách viết về đường thẳng rồi ra ngoài. Ông phải vừa đi vừa đọc thì chữ mới dễ vào, mà ông chỉ đi ở chỗ quen chân, nên ông đi quanh cây cột. Từ tối hôm trước, một sợi len ở cổ tay áo đã mắc vào cái đinh trên cột, nhưng ông không biết. Đến trưa, ông lại đứng trước cánh cửa của mình, đúng chỗ xuất phát. Ống tay áo đã tuột hết từ cổ tay lên đến khuỷu, và từ đó một sợi len xanh chạy qua sườn núi về đến cây cột.

Ông bảo mình đi ba vòng, cứ đọc một chương là đi một vòng. Oliver xem vệt cỏ bị giẫm, cũng thấy ba vòng. Nhưng khi con ngỗng chịu cho Alice lại gần, sợi len chỉ quấn quanh cột có một vòng.

Vậy sợi len đã đếm cái gì?

## Sợi len quay bao nhiêu

Sợi len luôn căng từ cây cột đến giáo sư. Ông đi thì sợi len quay. Vậy ta hãy hỏi: mỗi bước chân làm nó quay bao nhiêu?

Ở đây góc được đo bằng độ dài cung trên đường tròn bán kính 1, nên cả vòng là $2\pi$. Giả sử giáo sư đứng ở $(1;\ 0)$ và bước $0{,}1$ về bắc, vuông góc với sợi len. Sợi len quay khoảng $0{,}1$. Ở $(2;\ 0)$ ông cách cột xa gấp đôi, nên cũng bước ấy chỉ làm sợi len quay một nửa, tức là $0{,}05$. Còn nếu ông bước về đông, đi thẳng ra xa cột, thì sợi len dài thêm chứ không quay chút nào.

Vậy chỉ phần bước chân vuông góc với sợi len mới làm nó quay, và phần ấy được chia cho khoảng cách. Quay ngược chiều kim đồng hồ thì tính là cộng.

| Chỗ đứng | Bước đi | Phần vuông góc với sợi len | Khoảng cách | Góc quay, khoảng |
|---|---|---:|---:|---:|
| $(1;\ 0)$ | $(0;\ 0{,}1)$ | 0,1 | 1 | 0,1 |
| $(2;\ 0)$ | $(0;\ 0{,}1)$ | 0,1 | 2 | 0,05 |
| $(2;\ 0)$ | $(0{,}1;\ 0)$ | 0 | 2 | 0 |
| $(3;\ 4)$ | $(-0{,}4;\ 0{,}3)$ | 0,5 | 5 | 0,1 |

![Hình 1. Cùng một bước ở hai khoảng cách. Xa gấp đôi thì góc nhỏ đi một nửa. Ở đây vẽ bước dài 0,4 để nhìn rõ góc.](figs/01-vi.svg)

Bác đọc chong chóng xem bảng rồi bảo đây chính là việc bác vẫn làm, chỉ là mặc áo khác. Lấy phần của bước đi dọc theo một mũi tên nào đó, tức là ở đây có một ngọn gió. Chỉ còn phải tìm các mũi tên của nó. Chúng phải vuông góc với sợi len, mà đó là hướng của ngọn gió tròn $(-y;\ x)$ quen thuộc. Ở khoảng cách $r$ tính từ cột, gió tròn dài $r$, trong khi ta cần độ dài $\frac1r$. Vậy ta chia cho $r^2=x^2+y^2$:

$$A(x;\ y)=\left(\frac{-y}{x^2+y^2};\ \frac{x}{x^2+y^2}\right).$$

Ở $(3;\ 4)$ ta được $\frac1{25}(-4;\ 3)$, một mũi tên dài $\frac15$, đúng như cần có ở khoảng cách 5. Ta gọi đây là **gió góc**. Trong sách, nó có tên là trường góc. Tích phân đường của $A$ dọc theo một chuyến đi là toàn bộ góc quay của sợi len, cộng trừ gộp cả lại.

![Hình 2. Gió góc: mạnh ở gần cột, yếu ở xa. Mọi mũi tên được vẽ theo cùng một tỉ lệ, điểm giữa nằm đúng chỗ của nó.](figs/02-vi.svg)

::: {.verse}
**Chiếc áo len xanh**

| Sách rằng đường thẳng chẳng cong,
| Người xem sách ấy đi vòng quanh quanh.
| Sợi len tuột khỏi áo xanh,
| Theo chân ông chủ chạy thành vòng len.
|
| Lật lui trang, bước lùi liền,
| Một vòng len gỡ, nằm bên chân người.
| Đọc xong, tay áo cụt rồi,
| Có cây cột gỗ mỉm cười ấm thân.
:::

## Oliver với lấy cái xẻng

Mục 12.5 đã dạy Oliver một điều, và cậu đem ngọn gió này ra thử ngay. Theo quy tắc đạo hàm của thương, cả hai độ dốc đều là

$$\frac{\partial P}{\partial y}=\frac{y^2-x^2}{(x^2+y^2)^2}=\frac{\partial Q}{\partial x}.$$

Ở $(1;\ 2)$ cả hai bằng $\frac3{25}$, và ở mọi chỗ khác chúng cũng bằng nhau. Chỉ ở cây cột là không tính được gì, vì phải chia cho 0. "Qua rồi!" cậu reo lên và chạy đi lấy xẻng, vì như thế thì ngọn gió này hẳn phải có đồi.

Alice thì đi một vòng quanh cột. Ở khoảng cách $r$, mũi tên dài $\frac1r$ và chỉ dọc theo đường tròn.

| Khoảng cách $r$ | Gió mạnh $\frac1r$ | Cả vòng dài $2\pi r$ | Một vòng cho |
|---:|---:|---:|---:|
| 1 | 1 | $2\pi$ | $2\pi$ |
| 2 | $\frac12$ | $4\pi$ | $2\pi$ |
| 5 | $\frac15$ | $10\pi$ | $2\pi$ |

Trong ngọn gió có đồi, đi một vòng về chỗ cũ thì được 0. Ở đây lại được $2\pi$, khoảng $6{,}28$, trên mọi đường tròn quanh cột, dù nhỏ đến đâu. Vậy ngọn gió này không có đồi, tuy rằng nó qua được phép thử ở mọi chỗ có gió. Nhưng ở mục 12.5, phép thử chỉ hứa có đồi trên khu đất mà một ngọn đèn chiếu sáng được hết, còn khu đất này thiếu mất một chỗ. Đặt đèn ở đâu thì cây cột cũng hắt bóng. Ta từng hỏi lỗ hổng phải to cỡ nào mới làm hỏng quả đồi, và câu trả lời là thiếu một điểm cũng đủ.

Nếu Oliver cứ đắp thì được cái gì? Cậu bắt đầu ở $(1;\ 0)$ với độ cao 0, rồi sợi len quay được bao nhiêu thì đắp cao bấy nhiêu. Đến phía bắc cây cột, cậu cao $\frac\pi2$, đến phía tây cao $\pi$, đến phía nam cao $\frac{3\pi}2$. Về lại $(1;\ 0)$ thì phải cao $2\pi$, mà ở đó đã có chỗ bắt đầu của chính cậu, với độ cao 0. Cậu đã đắp một cầu thang xoắn, và bậc cuối nằm trên bậc đầu đúng một tầng.

![Hình 3. Cầu thang xoắn trên khu đất quanh cột. Sau một vòng, ta ở cao hơn 2π, ngay phía trên chỗ cũ.](figs/03-vi.svg)

Cầu thang ấy vẫn cứu được. Hãy trồng một hàng rào cây từ cột chạy thẳng về tây, dài mãi, và không cho ai vượt qua. Bây giờ đặt đèn ở $(1;\ 0)$ thì cả khu đất còn lại đều sáng. Theo mục 12.5 thì có đồi, và độ cao của nó chính là góc của sợi len, từ $-\pi$ ở bên này hàng rào đến $\pi$ ở bên kia. Vậy phải có đủ hai điều thì quả đồi mới hỏng: ngọn gió này, và lối đi vòng quanh chỗ bị thiếu. Cũng trên khu đất ấy, ngọn gió $(x;\ y)$ vẫn có đồi là $\frac12(x^2+y^2)$, dù có cột hay không. Còn gió $A$ thì có đồi ngay khi không ai đi vòng quanh cột được nữa.

## Bao giờ cũng tròn vòng

Bây giờ cho một người đi tùy thích, lúc gần lúc xa, tới tới lui lui, miễn là cuối cùng về đúng chỗ xuất phát và không giẫm lên cột. Lúc kết thúc, sợi len lại chỉ về đúng hướng ban đầu. Vậy nó đã quay một số nguyên vòng, và tổng của gió $A$ là một bội nguyên của $2\pi$. Thông thường, một tích phân đường có thể bằng bất cứ số nào, như $\frac{13}{15}$ hay $0{,}5$. Riêng tích phân này, chia cho $2\pi$ rồi thì chỉ có thể là 0, 1, $-1$, 2 và cứ thế. Số ấy gọi là **số vòng quấn** của đường đi quanh cột.

Nhờ đó ta hiểu được buổi sáng của giáo sư. Ông đi hai vòng ngược chiều kim đồng hồ, một vòng cho chương một, một vòng cho chương hai. Rồi ông muốn đọc lại chương hai. Tay ông lật ngược trang sách, còn chân ông cũng quay lại và đi lùi về một vòng lúc nào không hay. Kết quả là $2-1=1$.

![Hình 4. Góc quay của sợi len buổi sáng hôm ấy. Góc tăng lên đến hai vòng rồi giảm về một vòng. Những bước nhỏ tới lui rốt cuộc không ảnh hưởng gì.](figs/04-vi.svg)

Vậy đúng là ông đã đi ba vòng, và cỏ cũng ghi ba vòng, còn sợi len thì đếm các vòng ấy có kèm dấu.

## Một đường đi, ba cây cột

Có lần, trên tuyết sau chuồng gà, Oliver đã đi một vòng có thêm một vòng nhỏ lồng bên trong. Giả sử ta cắm vào mỗi phần của hình ấy một cây cột. Cùng một đường đi thì quấn quanh mỗi cột mấy vòng?

Chẳng cần lần ngón tay theo cả đường. Hãy đứng ở cột và nhìn mãi về một hướng, chẳng hạn hướng đông. Mỗi lần đường đi cắt ngang tầm nhìn này theo chiều lên bắc là sợi len vừa quét qua ngược chiều kim đồng hồ: ghi $+1$. Nếu cắt theo chiều xuống nam thì ghi $-1$. Cộng lại thì được số vòng quấn. Lý do là giữa hai lần cắt liên tiếp cùng dấu, sợi len phải quay trọn một vòng, còn một lần cộng rồi một lần trừ thì bù cho nhau.

| Cột | Các lần cắt khi nhìn về đông | Số vòng quấn |
|---|---|---:|
| $(0{,}25;\ 0)$, trong vòng nhỏ | $+1$, $+1$ | 2 |
| $(1;\ 0)$, giữa hai vòng | $+1$ | 1 |
| $(-0{,}6;\ 0)$, ở ngoài | hai lần lên bắc, hai lần xuống nam | 0 |

![Hình 5. Một đường đi và ba cây cột. Nét đứt là tầm nhìn về đông, vẽ hơi tách nhau cho dễ thấy, với $+1$ và $-1$ ở các chỗ cắt. Số lớn ở mỗi cột là số vòng quấn quanh cột ấy.](figs/05-vi.svg)

Ở cột thứ ba, ta cũng có thể nhìn về tây. Phía ấy không có đường đi nào, nên biết ngay là số 0. Nói chung, nếu kẻ được một đường thẳng mà đường đi nằm trọn một bên, còn cột đứng ở bên kia, thì chỉ cần quay lưng lại đường đi là thấy ngay số 0. Vậy số này thuộc về cả đường đi lẫn cây cột. Nếu cột nằm ngay trên đường đi thì số ấy không có nghĩa, vì một sợi dây dài bằng 0 chẳng chỉ về hướng nào.

Trong vật lý, ngọn gió này xuất hiện quanh dòng điện. Quanh một dây dẫn thẳng và dài có dòng điện chạy qua, lực từ tác dụng lên kim la bàn chạy thành vòng tròn, và càng ra xa càng yếu đi, đúng như $\frac1r$. Vì thế tổng của nó quanh dây không phụ thuộc đường đi, chỉ phụ thuộc số vòng đi quanh dây và độ mạnh của dòng điện. Muốn đo dòng điện trong dây thì không cần cắt dây ra. Định luật này là của Ampère, và ở đây ta tạm tin.

## Con đường đã đi

![Hình 6. Từ một góc quay nhỏ đến một số nguyên.](figs/06-vi.svg)

Bác đọc chong chóng cuộn len lại thành một cuộn. Số len ấy vừa đủ đan một ống tay áo, và con ngỗng giữ nửa mét cuối cùng. Từ đó giáo sư Abel đọc sách thì khoanh tay, và đi quanh cột theo chiều này bao nhiêu vòng thì cũng đi theo chiều kia bấy nhiêu.

::: {.verse}
**Sợi dây nhớ gì**

| Đi gần hoặc rất xa,
| Dù vội hay thong thả,
| Dây cứ lắc theo ta,
| Chuyện nhỏ rồi quên cả.
|
| Khi về nơi xuất phát,
| Dây cho một số nguyên:
| Vòng ngược kim thì cộng,
| Vòng xuôi kim trừ liền.
:::

Suốt sáu câu chuyện, ta đã đi xuôi gió rồi lại ngược gió. Với một sợi len trên bàn bếp, ta còn đếm được gì nữa?

## Bí mật toán học

> **Trường góc.** Trên mặt phẳng bỏ đi gốc tọa độ, đặt $A(x;\ y)=\left(\frac{-y}{x^2+y^2};\ \frac{x}{x^2+y^2}\right)$. Ở đó $A$ là trường đóng nhưng không bảo toàn. Trên mặt phẳng bỏ đi một tia đóng xuất phát từ gốc, $A$ bảo toàn, và góc của tọa độ cực là một hàm thế.
>
> **Số vòng quấn.** Cho $\mathbf r$ là đường đi khép kín, trơn từng khúc, và $p$ là một điểm không nằm trên đường ấy. Khi đó $w(\mathbf r;\ p)=\frac1{2\pi}\oint A(\mathbf r-p)\cdot d\mathbf r$.
>
> **Định lý.** Số vòng quấn $w(\mathbf r;\ p)$ là số nguyên. Nếu đi ngược lại đường ấy thì số này đổi dấu. Nếu đường đi nằm trong một nửa mặt phẳng mở không chứa $p$ thì số này bằng 0.
>
> **Lý do.** Cho $p=0$, gọi $\theta_0$ là một góc của điểm xuất phát, và đặt $\theta(t)=\theta_0+\int_a^tA(\mathbf r(s))\cdot\mathbf r'(s)\,ds$. Quay mũi tên $\mathbf r(t)/\lVert\mathbf r(t)\rVert$ ngược lại một góc $\theta(t)$. Theo quy tắc đạo hàm của tích, mũi tên thu được có vận tốc 0, vì mũi tên đầu quay với tốc độ $A(\mathbf r)\cdot\mathbf r'$ và ta quay ngược nó lại với đúng tốc độ $\theta'$ ấy. Vậy nó luôn là $(1;\ 0)$. Do đó lúc nào $\theta(t)$ cũng là một góc của $\mathbf r(t)$. Cuối đường ta ở đúng chỗ lúc đầu, nên $\theta(b)-\theta_0$ là một bội của $2\pi$.

Ký hiệu $\theta$ đọc là "tê-ta". $\mathbf r-p$ là mũi tên từ cột đến người đi, tức là ngọn gió được dời đến chỗ cây cột. Trong nửa mặt phẳng không chứa $p$, một ngọn đèn chiếu sáng được cả khu đất, nên có đồi, và đường đi khép kín cho 0.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Góc quay của một bước nhỏ | Phần vuông góc với sợi len, chia cho khoảng cách | Đo góc mà không cần thước đo góc |
| Gió $A$ | Gần cột thì mạnh, $\frac1r$ | Ví dụ qua được phép thử mà không có đồi |
| $2\pi$ trên mọi đường tròn | Cầu thang xoắn | Nhớ rằng thiếu một điểm cũng có thể làm hỏng quả đồi |
| Hàng rào cây | Góc từ $-\pi$ đến $\pi$ | Có lại quả đồi trên khu đất nhỏ hơn |
| Số vòng quấn | Ống tay áo: hai vòng đi, một vòng gỡ lại | Đếm vòng có kèm dấu |
| Tầm nhìn | Ba cây cột, một đường đi | Nhìn mà tìm ra số |

## Thử nghĩ xem

1. Số vòng quấn quanh gốc tọa độ của chuyến đi $(\cos3t;\ -\sin3t)$, với $t$ từ 0 đến $2\pi$, là bao nhiêu?
2. Một người đi một vòng ngược chiều kim đồng hồ trên đường tròn tâm $(3;\ 0)$, bán kính 1. Số vòng quấn quanh cột $(0;\ 0)$ là bao nhiêu? Nếu bán kính là 5 thì sao?
3. Sợi len căng từ cột đến $(1;\ 0)$, rồi bạn đi thẳng đến $(3;\ 3)$. Tổng của gió $A$ trên đường này là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Là $-3$: ba vòng, và theo chiều kim đồng hồ vì có dấu trừ. 2. Với bán kính 1, đường tròn nằm trong nửa mặt phẳng $x>0$, nơi không có cột, nên số ấy là 0. Với bán kính 5 thì cột nằm bên trong, và số ấy là 1. 3. Tổng ấy là góc quay của sợi len. Lúc đầu sợi len chỉ về đông, lúc cuối chỉ về đông bắc, và dọc đường không vòng quanh cột. Vậy tổng là $\frac\pi4$.
:::

## Ghi chú lịch sử

**Một lá thư có công thức.** Năm 1867, James Clerk Maxwell trao đổi thư về các nút thắt với Peter Guthrie Tait, người sau này lập danh sách mọi nút thắt có không quá bảy chỗ giao nhau. Maxwell quan tâm đến nút thắt vì điện và từ. Ngày 4 tháng 12, ông viết ra một tích phân lấy dọc theo hai đường khép kín trong không gian. Tích phân ấy đếm xem hai đường móc vào nhau mấy lần, như hai mắt xích. Ông không biết rằng Gauss đã tìm ra chính công thức ấy năm 1833 mà không công bố. Công thức của chương này đếm xem một đường đi quấn quanh cột mấy vòng. Cả hai đều là tổng dài của những mẩu nhỏ, và cả hai chỉ có thể cho số nguyên.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Topology and Scottish mathematical physics", MacTutor.*
