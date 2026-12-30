---
title: Con mèo nằm trên đèn xanh lam
form: 2
quote: "Màu tím tạm nghỉ, chờ tôi ngủ dậy."
by: "Mèo Euclid của giáo sư"
---

Alice có bốn mươi mốt lọ màu, mà không lọ nào có màu của bầu trời chiều hôm qua. Cô bé đã thử pha. Pha xong trông giống bát canh. Vì thế tối hôm sau, khi giáo sư Abel bảo rằng ông làm được màu ấy bằng ba chiếc đèn mà không cần chút màu vẽ nào, cô là người đầu tiên chạy lên gác xép.

Gác xép là căn phòng tối nhất trong nhà. Trên bàn có một đèn đỏ, một đèn xanh lá và một đèn xanh lam, cả ba cùng chiếu lên một tấm vải trắng. Mỗi đèn có một núm vặn với các vạch từ 0 đến 10. Vặn về 0 thì đèn tắt. Vặn đến 10 thì đèn sáng hết cỡ, đến 5 thì sáng bằng một nửa như thế. "Trong ba chiếc đèn có bao nhiêu màu?" giáo sư hỏi.

![Hình 1. Ba chiếc đèn, ba núm vặn và một tấm vải trắng. Chỗ nào hai đèn cùng chiếu tới thì ánh sáng cộng lại.](figs/01-vi.svg)

Oliver đã đếm xong. Đèn nào cũng chỉ có bật hoặc tắt, ba đèn thì được $2\cdot2\cdot2=8$ màu, kể cả màu tối đen. Cậu viết số 8 vào một mẩu giấy rồi gấp lại, để lát nữa đem ra khoe.

## Công thức pha gồm ba con số

Ánh sáng rất dễ ghi thành bộ số. Thành phần thứ nhất cho biết có bao nhiêu ánh sáng đỏ chiếu tới tấm vải, thành phần thứ hai là ánh sáng xanh lá, thành phần thứ ba là ánh sáng xanh lam. Mỗi vạch trên núm vặn cho một đơn vị. Vậy ba chiếc đèn là ba vector trong $\mathbb R^3$, tập hợp các bộ ba số:

$$\mathbf r=(1;0;0),\qquad \mathbf g=(0;1;0),\qquad \mathbf b=(0;0;1)$$

Các chữ này lấy từ tên màu trong tiếng Anh, là *red*, *green* và *blue*. Vặn một núm tức là nhân chiếc đèn ấy với một số. Cho cả ba đèn chiếu lên một tấm vải tức là cộng lại. Alice vặn đèn đỏ đến 7, đèn xanh lá đến 3, đèn xanh lam đến 9, và bầu trời chiều hôm qua hiện ra:

$$7\mathbf r+3\mathbf g+9\mathbf b=(7;\ 3;\ 9)$$

Nhân mỗi vector với một số rồi cộng tất cả lại, ta được một **tổ hợp tuyến tính** của các vector ấy. Những số đứng trước, ở đây là $7$, $3$ và $9$, gọi là các **hệ số**. Có thể nghĩ đến một công thức nấu ăn. Các vector là những thứ có sẵn trong tủ bếp, còn hệ số cho biết lấy mỗi thứ bao nhiêu. Hệ số cũng có thể bằng 0, nếu ta không cần đến chiếc đèn ấy.

| Màu | Núm đỏ | Núm xanh lá | Núm xanh lam | Ánh sáng trên vải |
|---|---:|---:|---:|---|
| Vàng | 10 | 10 | 0 | $(10;10;0)$ |
| Cam | 10 | 4 | 0 | $(10;4;0)$ |
| Tím | 5 | 0 | 9 | $(5;0;9)$ |
| Bầu trời chiều hôm qua | 7 | 3 | 9 | $(7;3;9)$ |
| Trắng | 10 | 10 | 10 | $(10;10;10)$ |
| Tối đen | 0 | 0 | 0 | $(0;0;0)$ |

![Hình 2. Công thức pha màu trời chiều. Mỗi núm vặn có một hệ số riêng.](figs/02-vi.svg)

Oliver mở mẩu giấy ra nhìn số 8. Chỉ tính các vạch nguyên thôi, mỗi núm đã có 11 vị trí, vậy là có $11\cdot11\cdot11=1331$ công thức. Mà giữa hai vạch bao giờ cũng còn một chỗ để dừng núm. Cậu cất mẩu giấy vào túi.

Ai hay pha màu vẽ sẽ không tin bảng này, vì màu vẽ đỏ trộn với màu vẽ xanh lá không ra màu vàng. Đèn thì thêm ánh sáng vào tấm vải tối. Màu vẽ thì bớt ánh sáng của tờ giấy trắng. Bát canh của Alice là từ đó mà ra, và trong truyện này ta chỉ cộng ánh sáng.

## Euclid đi ngủ

Chín giờ tối, cửa hé mở và Euclid bước vào. Euclid là con mèo của giáo sư. Mèo ta đen tuyền, và chẳng quan tâm gì đến màu sắc. Nhưng đèn thì ấm.

::: {.verse}
**Tối nay không có màu tím**

| Euclid lên gác xép,
| Dạo một vòng xem qua.
| Đèn đỏ: không buồn ngó,
| Đèn xanh lá: tránh xa.
|
| Đèn xanh lam ấm áp,
| Lại rộng vừa một thân.
| Chú xoay mình ba lượt
| Rồi khoanh đuôi ấp chân.
|
| Ai cần pha màu tím
| Cho bức tranh tối nay
| Nhớ khép cửa cho kỹ
| Kẻo mèo đến nằm ngay.
:::

Trong nhà này chưa ai dời được Euclid đi đâu, nên tối ấy coi như mất đèn xanh lam. Giáo sư lục trong hộp và tìm thấy một chiếc đèn nữa. Đèn này màu vàng, mỗi vạch cho $\mathbf y=(1;1;0)$, với chữ y trong *yellow*. Oliver yên tâm. Lúc nãy có ba chiếc đèn, bây giờ vẫn có ba chiếc đèn.

Alice muốn có màu tím $(5;0;9)$. Cô vặn cả ba núm suốt mười lăm phút. Tấm vải hết màu cam lại sang màu vàng chanh, rồi màu xanh như quả táo non, nhưng không lúc nào thành màu tím. Nhìn vào bộ số thì thấy lý do. Ba hệ số $x$, $y$, $z$ có là số nào đi nữa, tổng vẫn là

$$x\,(1;0;0)+y\,(0;1;0)+z\,(1;1;0)=(x+z;\ y+z;\ 0)$$

Thành phần thứ ba luôn bằng 0. Cả ba đèn đều không có chút xanh lam nào, nên không cách pha nào có được xanh lam.

![Hình 3. Con mèo nằm trên đèn xanh lam. Đèn vàng vào thay, nhưng thành phần xanh lam của mọi màu pha ra vẫn bằng 0.](figs/03-vi.svg)

Tệ hơn nữa, chiếc đèn vàng chẳng đem đến điều gì mới. Bản thân màu vàng pha được từ hai đèn kia: $\mathbf y=\mathbf r+\mathbf g$. Nếu núm vặn được mãi không hết thì ba chiếc đèn này làm được gì, hai đèn đỏ và xanh lá cũng làm được. Với những núm dừng ở 10, đèn vàng vẫn không cho màu nào mới, chỉ làm màu cũ sáng hơn: $10\mathbf r+10\mathbf y=(20;10;0)$, mà một mình đèn đỏ thì không sáng tới 20. Chẳng hạn, $6\mathbf r+0\mathbf g+4\mathbf y$ và $10\mathbf r+4\mathbf g$ là hai công thức cho cùng một màu cam $(10;4;0)$.

Khi trong một nhóm có vector nào đó là tổ hợp tuyến tính của các vector còn lại, ta nói nhóm ấy **phụ thuộc tuyến tính**. Cho vector pha được ấy về nghỉ, ta không mất màu nào. Nhưng phải chọn đúng. Trong nhóm đỏ, xanh lá, vàng và xanh lam, đèn vàng về được. Nếu đèn xanh lam về thì màu tím cũng đi theo. Khi không vector nào là tổ hợp của các vector còn lại, nhóm ấy **độc lập tuyến tính**, và vector nào cũng cần. Đỏ, xanh lá và xanh lam độc lập tuyến tính. Đỏ và xanh lá pha kiểu gì thì thành phần thứ ba vẫn bằng 0, nên không bao giờ ra xanh lam. Hai trường hợp kia cũng thế.

![Hình 4. Ba vector trong không gian. Mũi tên vàng nằm trong mặt phẳng của đỏ và xanh lá, còn mũi tên xanh lam chỉ ra ngoài mặt phẳng ấy.](figs/04-vi.svg)

Hình 4 cho thấy cùng điều đó bằng mũi tên. Mọi màu pha từ đỏ và xanh lá nằm trong một mặt phẳng. Mũi tên vàng cũng nằm trong mặt phẳng này. Chỉ có mũi tên xanh lam đi ra khỏi đó.

## Hai mũi tên trên giấy

Gác xép lúc này nồng mùi mèo nằm sưởi, nên cả nhà xuống bàn bếp làm tiếp. Trên giấy kẻ ô, Alice vẽ hai mũi tên $\mathbf u=(2;1)$ và $\mathbf v=(1;3)$. Chỉ đi dọc theo hai mũi tên này, tiến hoặc lùi, thì có đến được mọi chỗ trên tờ giấy không? Oliver chọn điểm $(8;9)$, vì trông có vẻ khó.

Alice kẻ tấm lưới trong Hình 5 rồi đếm. Từ gốc tọa độ, đi 3 bước theo mũi tên thứ nhất rồi 2 bước theo mũi tên thứ hai là đến:

$$3\mathbf u+2\mathbf v=(6;3)+(2;6)=(8;9)$$

![Hình 5. Hai mũi tên giăng một tấm lưới xiên trên giấy. Ba bước u và hai bước v dẫn đến (8; 9).](figs/05-vi.svg)

Hai vector **cùng phương** khi chúng nằm trên một đường thẳng hoặc trên hai đường thẳng song song, dù cùng hướng hay ngược hướng. Ở đây $\mathbf u$ và $\mathbf v$ không cùng phương, nên đến được $(8;9)$ không phải do may mắn. Đứng ở bất cứ chỗ nào trên giấy, hãy đi dọc theo phương của $\mathbf v$, tiến hoặc lùi. Đường thẳng chứa $\mathbf u$ có phương khác, nên thế nào ta cũng cắt đường thẳng ấy ở một chỗ nào đó. Trên Hình 5, từ $(8;9)$ lùi hai bước $\mathbf v$ thì gặp đường thẳng ấy ở $(6;3)$. Đoạn từ gốc tọa độ đến chỗ gặp là một bội của $\mathbf u$. Đoạn còn lại là một bội của $\mathbf v$. Bắt đầu ở đâu cũng làm được như thế, nên hai mũi tên là đủ cho cả tờ giấy. Còn tính hai hệ số ấy bằng cách nào thì phải đợi đến chương sau.

Với mũi tên, ta được phép làm nhiều hơn với đèn. Hệ số có thể là số âm, và khi ấy ta đi lùi. Còn chiếc đèn phát ra $-2$ vạch ánh sáng đỏ thì chưa ai làm được.

Nhưng lập luận trên có một điều kiện: hai mũi tên không được cùng phương. Oliver lấy $(1;2)$ và $(2;4)$. Mũi tên thứ hai chỉ là hai lần mũi tên thứ nhất, nên $y$ bước của mũi tên này bằng $2y$ bước của mũi tên kia, và mọi tổ hợp $x\,(1;2)+y\,(2;4)$ đều bằng $(x+2y)\,(1;2)$. Ta cứ đi tới đi lui trên một đường thẳng, còn cả phần giấy bên ngoài thì không đến được.

![Hình 6. Hai mũi tên cùng nằm trên một đường thẳng thì chỉ đi được trên đường thẳng ấy. Không đến được điểm (4; 3).](figs/06-vi.svg)

## Không gian sinh

Lấy mọi tổ hợp tuyến tính của một nhóm vector, với mọi hệ số có thể có, ta được **không gian sinh** của nhóm ấy. Nhiều sách gọi đó là bao tuyến tính. Không gian sinh trả lời câu hỏi ta đến được những đâu:

| Ta có | Không gian sinh là |
|---|---|
| Chỉ có vector $\mathbf 0$ | Một điểm, $\mathbf 0$ |
| Một mũi tên khác $\mathbf 0$ | Đường thẳng qua $\mathbf 0$ theo mũi tên ấy |
| Hai mũi tên trên cùng một đường thẳng qua $\mathbf 0$ | Vẫn đường thẳng ấy, không thêm gì |
| Hai mũi tên không cùng phương | Cả mặt phẳng chứa $\mathbf 0$ và hai mũi tên |
| Thêm mũi tên thứ ba nằm trong mặt phẳng ấy, như màu vàng | Vẫn mặt phẳng ấy |
| Thêm mũi tên thứ ba chỉ ra ngoài mặt phẳng, như màu xanh lam | Cả không gian $\mathbb R^3$ |

Không gian sinh nào cũng chứa vector $\mathbf 0$, vì ta được phép cho mọi hệ số bằng 0. Vậy một đường thẳng không đi qua gốc tọa độ không phải là không gian sinh của nhóm vector nào cả. Hàng cuối của bảng đúng vì cùng một lý do như lúc nãy. Đứng ở bất cứ chỗ nào trong không gian, ta đi dọc theo phương của mũi tên thứ ba, tiến hoặc lùi. Phương ấy không song song với mặt phẳng, nên thế nào ta cũng gặp mặt phẳng, mà trong mặt phẳng thì hai mũi tên là đủ.

Vậy chỉ đếm số vector thì chưa biết ta đi được đến đâu. Mỗi khi thêm một vector mới, phải hỏi xem các vector cũ có pha ra được vector mới ấy không.

Ở đâu cộng được mọi thứ với nhau, ở đó người ta pha trộn theo cách này:

| Ai pha trộn | Các vector | Các hệ số |
|---|---|---|
| Màn hình | Đèn nhỏ màu đỏ, xanh lá và xanh lam trong mỗi điểm sáng | Mỗi đèn sáng đến mức nào |
| Người nuôi ngựa | Các chất có trong một kilôgam yến mạch, cỏ khô hay ngô | Lấy mỗi thứ bao nhiêu kilôgam |
| Đàn ống | Âm của từng ống | Mỗi ống kêu to đến mức nào |

Vậy trong ba chiếc đèn có bao nhiêu màu? Có bao nhiêu bộ ba số từ 0 đến 10 thì có bấy nhiêu màu, tức là nhiều vô hạn. Chỉ tính số nguyên thì có 1331. Nhưng nếu có một con mèo nằm trên đèn xanh lam thì chỉ còn những bộ số kết thúc bằng số 0.

## Con đường đã đi

![Hình 7. Từ ba núm vặn đến không gian sinh.](figs/07-vi.svg)

Đến giờ đi ngủ, Euclid vẫn nằm trên đèn xanh lam. Alice ngồi cạnh nó, viết bài thơ dưới ánh đèn vàng:

::: {.verse}
**Vài mũi tên đi được đến đâu**

| Mũi tên một chiếc kéo ra,
|     Thu vào, quay ngược, vẫn là một đường.
| Có thêm một mũi khác phương,
|     Khắp trang giấy trắng có đường tới nơi.
|
| Cùng phương thì dẫu thêm mười
|     Vẫn trên đường cũ, chẳng dời sang ngang.
| Đếm đèn chớ vội khoe khoang:
|     Đỏ, xanh pha được thì vàng bớt đi.
:::

Từ cửa sổ gác xép nhìn xuống thấy con đường làng. Một chiếc xe chở táo đứng đó, một bánh lọt xuống rãnh. Ông chủ xe kéo, con ngựa của ông cũng kéo, nhưng mỗi bên kéo một hướng. Bây giờ Alice đã biết cộng hai mũi tên ấy lại. Nhưng cô muốn biết một chuyện khác. Trong một cú kéo, được mấy phần sức đi dọc theo con đường, là lối xe cần đi?

## Bí mật toán học

> Cho $\mathbf v_1,\ldots,\mathbf v_k$ là các vector có cùng số thành phần.
>
> **Tổ hợp tuyến tính:** vector $c_1\mathbf v_1+c_2\mathbf v_2+\cdots+c_k\mathbf v_k$. Các số thực $c_1,\ldots,c_k$ là các **hệ số**.
>
> **Không gian sinh:** tập hợp mọi tổ hợp tuyến tính của $\mathbf v_1,\ldots,\mathbf v_k$. Không gian sinh luôn chứa $\mathbf 0$.
>
> **Phụ thuộc tuyến tính:** có một vector là tổ hợp tuyến tính của các vector còn lại, hoặc cả nhóm chỉ có một vector là $\mathbf 0$. Nếu không như vậy, các vector **độc lập tuyến tính**.
>
> Trong $\mathbb R^2$, không gian sinh của hai vector là cả mặt phẳng khi và chỉ khi không vector nào là bội của vector kia.

Các số nhỏ viết dưới chân chữ chỉ dùng để đếm: $\mathbf v_1$ là vector thứ nhất, $c_1$ là hệ số đi kèm. Chữ $k$ cho biết có bao nhiêu vector, còn các dấu chấm thay cho những vector ở giữa. Với ba chiếc đèn thì $k$ bằng 3. Một mình vector $\mathbf 0$ cũng tính là phụ thuộc, vì bỏ đi chẳng mất gì: không có mũi tên nào thì ta vẫn đứng ở $\mathbf 0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổ hợp tuyến tính | Ba núm vặn và một tấm vải | Pha một vector từ những vector khác |
| Hệ số | Con số ở núm vặn | Cho biết lấy mỗi thứ bao nhiêu |
| Không gian sinh | Tấm lưới xiên trên giấy | Biết mọi chỗ ta đến được |
| Phụ thuộc | Vàng là đỏ và xanh lá | Tìm ra vector thừa |
| Độc lập | Đỏ, xanh lá, xanh lam: không hai đèn nào pha ra đèn thứ ba | Biết rằng không vector nào thừa |

## Thử nghĩ xem

1. Có một đèn đỏ, một đèn xanh lam và một đèn cho ánh sáng $(1;0;1)$. Thành phần nào luôn bằng 0? Hãy kể một màu trong bảng đầu tiên không thể pha được.
2. Tìm điểm ta đến được với $2\mathbf u-1\mathbf v$, khi $\mathbf u=(2;1)$ và $\mathbf v=(1;3)$. Vì sao đèn không làm được như thế?
3. Một đường thẳng đi qua hai điểm $(0;1)$ và $(1;2)$. Vì sao đường ấy không phải là không gian sinh của nhóm vector nào?

::: {.answers}
**Lời giải.** 1. Thành phần thứ hai, xanh lá, luôn bằng 0. Vì thế không pha được màu cam, vàng, trắng và màu trời chiều, còn màu tím và tối đen thì được. 2. $(4;2)-(1;3)=(3;-1)$. Có một hệ số âm, mà không đèn nào lấy bớt được ánh sáng trên tấm vải. 3. Không gian sinh nào cũng chứa $\mathbf 0=(0;0)$, vì mọi hệ số đều có thể bằng 0. Đường thẳng này cắt trục đứng ở 1, không đi qua gốc tọa độ.
:::

## Ghi chú lịch sử

**Ba chiếc đèn chiếu và một dải ruy băng.** Ngày 17 tháng 5 năm 1861, James Clerk Maxwell giảng về màu sắc tại Viện Hoàng gia ở London. Người ta đã chụp một dải ruy băng nhiều màu ba lần, qua một chất lỏng màu đỏ, một màu xanh lá và một màu xanh lam. Sau đó ba đèn chiếu ba tấm ảnh chồng lên một màn, mỗi tấm qua đúng chất lỏng đã dùng khi chụp, và dải ruy băng hiện ra có màu. Chính Maxwell nói rằng hình chưa hoàn hảo, vì hai tấm ảnh đỏ và xanh lá nhạt hơn tấm xanh lam. Màn hình ngày nay vẫn dùng cách pha ấy. Mỗi điểm sáng có ba đèn nhỏ, và mỗi màu là một bộ ba hệ số.

*Nguồn: J. C. Maxwell, "On the Theory of Three Primary Colours", 1861, trong The Scientific Papers of James Clerk Maxwell, tập 1, 1890.*

**Một thầy giáo ở Stettin.** Ý tưởng về không gian sinh có từ lâu trước khi nhiều người biết đến. Hermann Grassmann dạy học ở Stettin. Năm 1844 ông in một cuốn sách lớn về những đại lượng làm nên từ các hướng độc lập, bằng cách cộng và kéo giãn. Hầu như không ai đọc. Chín năm sau, ông viết về một chuyện gần gũi hơn, ai cũng từng thấy tận mắt, là cách pha màu, và ở đó ông cũng suy nghĩ theo lối ấy. Cộng hai ánh sáng thì được một ánh sáng mới, cũng như cộng hai mũi tên thì được một mũi tên mới.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Hermann Günter Grassmann", MacTutor, Đại học St Andrews.*
