---
title: Công bằng với cả hai
form: 2
quote: "Tôi được giới thiệu với đủ hai trăm vị khách. Nghe đồn món súp hôm ấy ngon lắm."
by: "Một trung úy, sau buổi khiêu vũ đầu tiên trong đời"
---

Trong phòng ghép nối của Xưởng Tối có một cái quầy, trên quầy treo tấm bảng gỗ đề: CHỈ NHẬN TỪNG CẶP. Chưa ai bị đuổi về một cách bất lịch sự. Khách mà đến một mình thì ông giữ quầy nhìn khách, nhìn sang chỗ trống bên cạnh, rồi lộ vẻ buồn đến nỗi phần lớn khách tự quay ra tìm thêm một người nữa.

Mặt quầy có hai chiếc khay đồng, một bên trái, một bên phải. Ở Xưởng Tối, thứ gì sắp được ghép với nhau thì trước hết phải ra đây làm quen. Ông giữ quầy không đời nào vặn một con bu lông vào chiếc đai ốc chưa từng quen biết. Lúc này chưa ai biết con bu lông nào rồi sẽ về với đai ốc nào, cho nên mọi bu lông ở khay trái đều phải gặp đủ mọi đai ốc ở khay phải. Hai bên chạm ren vào nhau một lát, ông giữ quầy xướng tên cả hai, rồi gọi cặp tiếp theo.

![Hình 1. Cái quầy trong phòng ghép nối. Hai chiếc túi luôn đến cùng nhau, mỗi túi một khay.](figs/01-vi.svg)

Giáo sư Abel sai Oliver và Alice mang xuống hai chiếc túi. Túi trái có $2$ bu lông sắt và $3$ bu lông đồng. Túi phải có $6$ đai ốc tròn và $1$ đai ốc vuông. Viết thành bộ số, hai túi là $(2;\ 3)$ và $(6;\ 1)$. Oliver đếm được mười hai món, đoán rằng sẽ có chừng mười hai lượt giới thiệu, và ngồi xuống chờ.

## Ai cũng phải gặp ai

Cậu chờ gần một tiếng đồng hồ. Có tới ba mươi lăm lượt giới thiệu, vì mỗi con trong năm con bu lông đều phải gặp đủ bảy chiếc đai ốc.

![Hình 2. Mỗi chấm là một lượt giới thiệu. Mỗi hàng chấm là của một con bu lông, mỗi cột chấm là của một chiếc đai ốc.](figs/02-vi.svg)

Có bốn kiểu gặp nhau, và muốn biết mỗi kiểu có bao nhiêu lượt thì không cần đếm chấm. Hai bu lông sắt gặp sáu đai ốc tròn, vậy sắt với tròn gặp nhau $2\cdot6=12$ lượt. Ba kiểu kia cũng tính như thế. Ông giữ quầy viết bốn con số lên giấy kẻ ô, mỗi loại bu lông một hàng, mỗi loại đai ốc một cột:

$$\begin{pmatrix}2\cdot6&2\cdot1\\3\cdot6&3\cdot1\end{pmatrix}=\begin{pmatrix}12&2\\18&3\end{pmatrix}$$

Rồi ông lấy tờ biểu phí xuống. Không phải cuộc gặp nào cũng cùng một giá. Sắt với tròn là chỗ bạn cũ, một xu là đủ. Còn đồng với vuông thì có chuyện không vui từ đời nào chẳng ai nhớ, nên ông phải nói thêm vài lời dễ nghe với cả hai bên.

| Cuộc gặp | Số lượt | Phí một lượt (xu) | Thành tiền |
|---|---:|---:|---:|
| Sắt với tròn | 12 | 1 | 12 |
| Sắt với vuông | 2 | 4 | 8 |
| Đồng với tròn | 18 | 2 | 36 |
| Đồng với vuông | 3 | 5 | 15 |
| **Hóa đơn** | **35** | | **71** |

Oliver trả $71$ xu rồi hỏi luôn: lần sau mang nhiều hơn thì hết bao nhiêu?

## Gấp đôi

Trước hết, giả sử chỉ túi trái thay đổi. Mang $4$ bu lông sắt và $6$ bu lông đồng, đai ốc vẫn như cũ, thì kiểu gặp nào cũng nhiều gấp đôi. Hóa đơn cũng gấp đôi $71$, tức là $142$. Còn nếu chỉ thêm một con bu lông sắt vào túi trái cũ, các cuộc gặp cũ vẫn y nguyên, riêng con mới đến phải gặp bảy đai ốc, tốn $6\cdot1+1\cdot4=10$ xu. Hóa đơn tăng từ $71$ lên $81$.

Đó chính là hai quy tắc của một cỗ máy tuyến tính: đẩy mạnh gấp đôi thì kết quả gấp đôi, và kết quả của một tổng bằng tổng các kết quả. Giữ nguyên túi phải thì hóa đơn là một cỗ máy tuyến tính nhận túi trái. Giữ nguyên túi trái thì hóa đơn là một cỗ máy tuyến tính nhận túi phải. Ông giữ quầy công bằng với cả hai bên là theo nghĩa ấy.

Hôm sau Oliver mang gấp đôi mọi thứ. Cậu nhớ gấp đôi bu lông thì hết $142$ xu, bèn đếm đủ $142$ xu đặt lên quầy và chúc ông một ngày tốt lành. Ông giữ quầy không động đến tiền. Ông viết số $284$ lên một mẩu giấy rồi xoay lại cho Oliver đọc.

![Hình 3. Hóa đơn cũ là một viên gạch. Gấp đôi bu lông thì được hai viên, gấp đôi cả bu lông lẫn đai ốc thì được bốn viên.](figs/03-vi.svg)

Mẩu giấy viết đúng. Mỗi cuộc gặp cũ nay diễn ra bốn lần, vì trước có một con bu lông thì nay có hai, và với mỗi con ấy, trước có một chiếc đai ốc thì nay cũng có hai. Hóa đơn tăng gấp đôi vì bu lông, rồi con số đã gấp đôi ấy lại tăng gấp đôi lần nữa vì đai ốc.

Một quy tắc nhận hai vector, và tuyến tính theo từng vector khi vector kia được giữ nguyên, gọi là quy tắc **song tuyến tính**. Ta viết kết quả là $\beta(\mathbf v,\mathbf w)$. Gấp đôi cả hai túi thì:

$$\beta(2\mathbf v,2\mathbf w)=2\,\beta(\mathbf v,2\mathbf w)=4\,\beta(\mathbf v,\mathbf w).$$

Trong túi không nhất thiết là những món nguyên vẹn. Ai còn nợ bu lông thì ông giữ quầy ghi dấu trừ, và có người từng thấy ông giới thiệu nửa chiếc đai ốc. Vậy các số trong túi có thể là số thực bất kỳ. Cả câu chuyện này vẫn đúng y như thế trên mọi trường $F$, nghĩa là với mọi loại số có thể cộng, trừ, nhân, chia theo các quy tắc quen thuộc.

## Mỗi lần một túi

Hai trăm tám mươi tư xu không phải là ít, nên Oliver tìm cách trả rẻ hơn. Cậu lập luận rằng hóa đơn cũng là một loại máy, mà máy tuyến tính thì đưa vào từng phần cũng được. Cặp túi này là tổng của hai phần: bu lông đi với một túi rỗng, và một túi rỗng đi với đai ốc.

$$(\mathbf v,\mathbf w)=(\mathbf v,\mathbf 0)+(\mathbf 0,\mathbf w)$$

Hôm đầu, cậu mang bu lông đến và đặt lên khay phải một chiếc túi rỗng. Ông giữ quầy cúi chào, không thấy ai để giới thiệu, và tính $0$ xu. Hôm sau, đai ốc đến cùng một túi rỗng bên trái. Lại $0$ xu. Vậy là Oliver tiết kiệm được trọn cả hóa đơn, và suốt quãng cầu thang đi lên, cậu giảng cho Alice nghe phương pháp ấy. Lên đến nơi, cô bé hỏi: thế con bu lông nào đã gặp chiếc đai ốc nào?

::: {.verse}
**Chào nhau**

| "Chào anh," bu lông nói.
| "Chào cậu," đai ốc thưa.
| Ba mươi lăm lượt ấy
| Gần trọn một giờ trưa.
|
| Thêm một bu lông mới
| Là thêm bảy lời chào,
| Vì bảy chàng đai ốc
| Chẳng bỏ sót người nào.
|
| Khay này đông gấp đôi,
| Khay kia cũng gấp đôi.
| Cậu bé nhìn tờ giấy:
| "Gấp bốn lần, trời ơi!"
:::

Vậy quy tắc song tuyến tính và quy tắc tuyến tính là hai chuyện khác nhau, dù tên gọi nghe như anh em họ. Nếu hóa đơn tuyến tính theo cả cặp, nó phải bằng tổng của hai lần đến với túi rỗng, tức là $0+0$, bất kể trong túi có gì. Chỉ có quy tắc lúc nào cũng trả lời $0$ mới vừa tuyến tính theo cả cặp, vừa song tuyến tính.

## Phần khó đã có tấm bảng lo

Nghe thì như tin buồn. Bao nhiêu điều đã học về máy tuyến tính, nào hạt nhân, nào tấm biển, nào hạng, dường như chẳng dùng được cho một quy tắc nhận hai vector. Nhưng hãy xem lại cách ông giữ quầy lập hóa đơn. Số bên trái chỉ nhân với số bên phải đúng một lần, lúc ông điền tấm bảng. Từ đó trở đi, ông chỉ lấy từng số trong bảng nhân với một mức phí cố định rồi cộng lại. Gọi tấm bảng là $X$, ta có

$$L(X)=1\cdot X_{11}+4\cdot X_{12}+2\cdot X_{21}+5\cdot X_{22},$$

trong đó $X_{12}$ là số ở hàng $1$, cột $2$. Quy tắc này tuyến tính theo tấm bảng. Bảng gấp đôi thì tiền gấp đôi, và cộng hai bảng theo từng ô thì hai hóa đơn cũng cộng lại. Khi cả hai túi đều gấp đôi, tấm bảng lớn gấp $4$ lần bảng cũ, và con số $284$ từ đó mà ra.

![Hình 4. Đường tới hóa đơn có hai chặng. Chỉ chặng đầu mới nhân hai túi với nhau.](figs/04-vi.svg)

Bảng gồm mọi tích của một số trong $\mathbf v$ với một số trong $\mathbf w$ gọi là **bảng tích** của hai bộ số. Nhiều sách gọi là tích ngoài, nhưng cái tên ấy sách này để dành cho Chương 12. Ta viết bảng tích bằng một ký hiệu mới, dấu nhân nằm trong vòng tròn:

$$(2;\ 3)\otimes(6;\ 1)=\begin{pmatrix}12&2\\18&3\end{pmatrix}$$

Ở phòng ghép nối, người ta gọi đó là **tấm phiếu** của cặp túi. Văn phòng tầng trên muốn biết công việc mất bao nhiêu phút, nên gửi xuống một tờ biểu thứ hai: hàng sắt là $2$ và $1$ phút, hàng đồng là $1$ và $3$ phút. Chẳng ai phải giới thiệu lại. Ông giữ quầy đặt tờ biểu mới lên tấm phiếu cũ và tính: $12\cdot2+2\cdot1+18\cdot1+3\cdot3=53$ phút.

## Biểu phí nào cũng được

Có quy tắc song tuyến tính nào cần nhiều hơn một tờ biểu phí không? Lấy một quy tắc $\beta$ mà ta chưa biết gì, ngoài một điều: quy tắc ấy công bằng với cả hai bên. Gọi $\mathbf a$ và $\mathbf b$ là một bu lông sắt và một bu lông đồng, $\mathbf c$ và $\mathbf d$ là một đai ốc tròn và một đai ốc vuông. Hai túi là $2\mathbf a+3\mathbf b$ và $6\mathbf c+\mathbf d$. Ta tách túi trái trước, rồi tách túi phải:

$$\begin{gathered}\beta(2\mathbf a+3\mathbf b,\ 6\mathbf c+\mathbf d)\\=2\,\beta(\mathbf a,6\mathbf c+\mathbf d)+3\,\beta(\mathbf b,6\mathbf c+\mathbf d)\\=12\,\beta(\mathbf a,\mathbf c)+2\,\beta(\mathbf a,\mathbf d)+18\,\beta(\mathbf b,\mathbf c)+3\,\beta(\mathbf b,\mathbf d)\end{gathered}$$

Bốn số trên tấm phiếu tự hiện ra, dù không ai gọi. Phần còn lại của quy tắc chỉ là bốn câu trả lời cho bốn cặp món lẻ, và đó là bốn số trên tờ biểu phí. Ngược lại, in bốn số nào lên tờ biểu cũng được: quy tắc "nhân phiếu với biểu phí theo từng ô rồi cộng" bao giờ cũng song tuyến tính.

Nhờ thế ta đếm được loại quy tắc này. Bên trái có $m$ loại, bên phải có $n$ loại, thì tờ biểu có $mn$ ô. Nếu kết quả không phải một số mà là cả một bộ số, như vừa xu vừa phút, thì mỗi số trong bộ cần một tờ biểu riêng. Ở đây có $2\cdot2\cdot2=8$ số được tự do chọn.

Nhiều người quen cũ hóa ra cũng là những tờ biểu đặt lên cùng một tấm phiếu:

| Quy tắc | Tờ biểu | Kết quả với $(2;\ 3)$ và $(6;\ 1)$ |
|---|:---:|---|
| Tích vô hướng | $\begin{pmatrix}1&0\\0&1\end{pmatrix}$ | $12+3=15$ |
| Diện tích có dấu, như ở Chương 10 | $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ | $2-18=-16$ |
| Tích của $2+3t$ và $6+t$ | ba tờ | $12+20t+3t^2$ |

Ở dòng cuối, tích của hai đa thức, tờ thứ nhất lấy ra số $12$, tờ thứ hai cộng $2$ với $18$, tờ thứ ba lấy ra số $3$. Tích của hai ma trận cũng song tuyến tính, và truyện 11.7 sẽ bày các tờ biểu của phép nhân ấy.

![Hình 5. Một tấm phiếu và năm tờ biểu. Ô trắng là mức phí 0.](figs/05-vi.svg)

Không phải quy tắc nào nhận hai túi cũng thuộc loại này. Bưu điện lấy mỗi món một xu, bất kể món ấy nằm trong túi nào. Hai túi hết $5+7=12$ xu, và khi gấp đôi bu lông thì hết $10+7=17$ xu. Như vậy chưa phải gấp đôi. Còn nếu dọc đường bu lông sắt cọ xước bu lông đồng, mỗi con sắt làm xước mỗi con đồng một vết, thì có $2\cdot3=6$ vết xước, và khi gấp đôi bu lông thì có $4\cdot6=24$ vết. Thế là gấp bốn, dù chỉ một túi được gấp đôi. Quy tắc để một túi tự gặp chính mình thì không công bằng theo nghĩa của chúng ta.

![Hình 6. Kết quả của mỗi quy tắc khi chỉ túi trái được gấp đôi. Quy tắc song tuyến tính phải chạm đúng vạch đứt nét. Mỗi cặp cột có tỉ lệ riêng.](figs/06-vi.svg)

## Hai tấm phiếu trên một chiếc đinh

Tối đến, ông giữ quầy cộng hết các tấm phiếu trong ngày, vì một tấm bảng lớn cho ra tổng tiền của cả ngày chẳng kém gì năm mươi tấm bảng nhỏ. Việc này dẫn tới một chuyện. Có vị khách mang một bu lông sắt với một đai ốc tròn. Một vị khác mang một bu lông đồng với một đai ốc vuông. Phiếu của hai người cộng lại thành:

$$\begin{pmatrix}1&0\\0&0\end{pmatrix}+\begin{pmatrix}0&0\\0&1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

Không có cặp túi nào cho ra tấm bảng ấy. Túi trái phải có cả sắt lẫn đồng, túi phải phải có cả tròn lẫn vuông, mà như thế thì sắt đã gặp vuông, và góc trên bên phải không thể là $0$. Vậy tổng của hai tấm phiếu chưa chắc đã là một tấm phiếu. Ông giữ quầy vẫn cất những tấm bảng như thế cùng chỗ với các tấm khác. Tất cả các bảng họp lại thành một không gian vector, và ở đó những tờ biểu tuyến tính của ông mới có đất làm việc. Phiếu của từng cặp túi chỉ là một phần các điểm trong không gian ấy.

## Con đường đã đi

![Hình 7. Con đường của truyện này.](figs/07-vi.svg)

Alice còn một câu hỏi. Tấm phiếu chỉ ghi bốn con số chứ không ghi tên ai. Liệu hai cặp túi khác nhau có thể nhận cùng một tấm phiếu không? Ông giữ quầy gập tập giấy lại. "Mai hai cô cậu cùng đến nhé," ông nói, "và đừng cho nhau biết mình mang gì."

## Bí mật toán học

> Cho $V$, $W$ và $U$ là các không gian vector trên trường $F$.
>
> Ánh xạ $\beta$ đưa $\mathbf v$ trong $V$ và $\mathbf w$ trong $W$ tới $\beta(\mathbf v,\mathbf w)$ trong $U$ gọi là **song tuyến tính** nếu nó tuyến tính theo $\mathbf v$ với mỗi $\mathbf w$ cố định, và tuyến tính theo $\mathbf w$ với mỗi $\mathbf v$ cố định.
>
> Cho $\mathbf e_1,\dots,\mathbf e_m$ là một cơ sở của $V$ và $\mathbf f_1,\dots,\mathbf f_n$ là một cơ sở của $W$. Nếu $\mathbf v$ có các tọa độ $v_i$ và $\mathbf w$ có các tọa độ $w_j$ thì
>
> $$\beta(\mathbf v,\mathbf w)=\sum_{i=1}^m\sum_{j=1}^n v_iw_j\,\beta(\mathbf e_i,\mathbf f_j).$$
>
> Có thể chọn $mn$ giá trị $\beta(\mathbf e_i,\mathbf f_j)$ là những vector bất kỳ của $U$, và chúng xác định $\beta$. Nếu $U$ hữu hạn chiều, các ánh xạ song tuyến tính lập thành một không gian có số chiều $mn\cdot\dim U$.
>
> **Bảng tích** của hai bộ số là bảng có số $v_iw_j$ ở hàng $i$, cột $j$. Mỗi ánh xạ song tuyến tính là việc lập bảng này rồi áp dụng một ánh xạ tuyến tính.

Cách đọc các ký hiệu: hai dấu $\sum$ bảo ta cộng theo mọi hàng $i$ và mọi cột $j$, nên tổng có $mn$ số hạng. Số $v_iw_j$ nằm trên tấm phiếu, còn $\beta(\mathbf e_i,\mathbf f_j)$ nằm trên tờ biểu. Ông giữ quầy viết hai bộ số theo chiều ngang. Nhiều sách viết cả hai thành cột, và khi ấy tấm bảng là tích ma trận $\mathbf v\mathbf w^{\mathsf T}$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Song tuyến tính | Chỉ một túi thay đổi, hóa đơn tăng theo cùng tỉ lệ | Nhận ra đủ loại phép nhân |
| Cả hai gấp đôi | Bốn viên gạch | Không lẫn song tuyến tính với tuyến tính |
| Túi rỗng | Một cái cúi chào và hóa đơn 0 xu | Hiểu vì sao không thể trả làm hai nửa |
| Bảng tích, tấm phiếu | Bảng ghi mọi cuộc gặp | Chỉ phải nhân hai bên với nhau một lần |
| Tờ biểu | Mức phí đặt lên tấm phiếu | Biến quy tắc song tuyến tính thành tuyến tính |
| Tổng các tấm phiếu | Hai vị khách trên một chiếc đinh | Hiểu vì sao cần giữ mọi tấm bảng |

## Thử nghĩ xem

1. Túi trái là $(1;\ 2)$, túi phải là $(3;\ 5)$. Hãy viết tấm phiếu và tính hóa đơn bằng xu.
2. Oliver mang số bu lông gấp ba và số đai ốc gấp năm so với hôm đầu. Hóa đơn là bao nhiêu?
3. Quy tắc thứ nhất lấy số đầu bên trái nhân với số thứ hai bên trái. Quy tắc còn lại lấy số đầu bên trái nhân với số thứ hai bên phải. Quy tắc nào song tuyến tính, và tờ biểu của nó là gì?

::: {.answers}
**Lời giải.** 1. Tấm phiếu là $\begin{pmatrix}3&5\\6&10\end{pmatrix}$, hóa đơn là $3\cdot1+5\cdot4+6\cdot2+10\cdot5=85$ xu. 2. $3\cdot5\cdot71=1065$ xu. 3. Quy tắc còn lại, với tờ biểu $\begin{pmatrix}0&1\\0&0\end{pmatrix}$. Với quy tắc thứ nhất, túi trái gấp đôi thì kết quả gấp bốn.
:::

## Ghi chú lịch sử

**Phép nhân giữ lại tất cả.** Vào những năm 1880, J. Willard Gibbs, giáo sư ở Yale, cho in một tập bài giảng, trong đó hai vector được viết cạnh nhau và nhân với nhau mà không kèm thêm quy tắc nào. Ông gọi đó là dạng tổng quát nhất của tích hai vector và đặt tên là "tích bất định". Trước ông, nhà toán học Grassmann từng xét một phép nhân như vậy rồi gạt đi, vì thấy hình như không có ứng dụng gì quan trọng. Gibbs thì viết rằng ông thiên về ý coi đây là phép nhân quan trọng hơn cả, vì từ đó suy ra được những phép nhân khác. Ông giữ quầy hẳn sẽ đồng ý: tấm phiếu trước, tờ biểu sau.

*Nguồn: J. W. Gibbs, "Elements of Vector Analysis", mục 114, và "Multiple Algebra", trong The Scientific Papers of J. Willard Gibbs, tập 2, 1906.*
