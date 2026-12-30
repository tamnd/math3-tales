---
title: Không thừa một con ốc
form: 2
quote: "Cái đồng hồ này người ta lắp thừa một bánh răng. Tớ vừa sửa xong."
by: "Oliver, bên cái đồng hồ không chạy nữa"
---

Trước khi bán trà, ông Edmund là thợ khóa, và đến giờ hễ có cánh cửa nào trở chứng, người ta vẫn cho gọi ông. Cô bé Alice và cậu bé Oliver gọi ông vì một cái cần gạt. Cái cần tuột ra, nằm trong tay Oliver, còn cỗ máy thì đứng đó, hàng cửa sổ trên có số 2 và 1, hàng dưới có 2 và 2, sau lưng thủng một lỗ.

Hai bạn cứ nghĩ sẽ có một người đeo tạp dề, xách cái thùng to tướng. Ông Edmund đến với một hộp xì gà. Trong hộp có ba món đồ nghề. Ông bày chúng thành hàng trên bàn, nhìn cỗ máy, rồi lại nhìn cái hộp, như thể đang tự hỏi mình có mang thừa hay không.

"Phải tháo tung ra thôi," ông nói, "rồi lắp lại."

Chuyện ấy thì Oliver biết. Cậu từng tháo một cái đồng hồ, và cậu vẫn còn giữ cái bánh răng bị thừa. Liệu chỉ với ba món đồ nhỏ, ta có tháo được mọi cỗ máy cho đến khi chỉ còn cỗ máy không làm gì, rồi lắp lại mà không thừa một con ốc nào không?

## Ba món đồ nghề

Ông Edmund làm việc trên các hàng cửa sổ. Mỗi món đồ chỉ làm một việc nhỏ.

| Món | Làm gì với các hàng | Ví dụ khi có hai hàng | Muốn trở lại thì |
|---|---|---|---|
| Thứ nhất | Đổi chỗ hai hàng | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | Dùng lại chính món ấy |
| Thứ hai | Nhân một hàng với một số $c$ khác 0 | $\begin{pmatrix}\frac12&0\\0&1\end{pmatrix}$ | Dùng món thứ hai với số $\frac1c$ |
| Thứ ba | Cộng bội của một hàng vào hàng khác | $\begin{pmatrix}1&0\\-1&1\end{pmatrix}$ | Dùng món thứ ba với bội trái dấu |

Bạn nào từng giải hệ phương trình bằng cách khử ẩn, như ở Chương 2, thì đã quen ba việc này. Điều mới nằm ở cột thứ ba của bảng. Mỗi món đồ nghề cũng là một cỗ máy, một ma trận vuông, gọi là **ma trận sơ cấp**.

![Hình 1. Hộp xì gà. Món nào cũng chỉ khác ma trận đơn vị một chút.](figs/01-vi.svg)

Làm sao tìm được ma trận ấy? Ông Edmund chỉ cho xem. Ông lấy cỗ máy không làm gì cả, tức ma trận đơn vị $I$, rồi đem món đồ làm với *chính cỗ máy ấy*. Nếu món thứ ba lấy hàng 2 trừ hàng 1, thì hai hàng $(1,0)$ và $(0,1)$ thành $(1,0)$ và $(-1,1)$. Cái hiện ra lúc này chính là món đồ nghề.

Vì sao món đồ làm đúng việc ấy với mọi cỗ máy? Hãy nhân món đồ vào bên trái rồi xem hàng 2 của kết quả:

$$\begin{pmatrix}1&0\\-1&1\end{pmatrix}\begin{pmatrix}2&1\\2&2\end{pmatrix}=\begin{pmatrix}2&1\\0&1\end{pmatrix}$$

Hàng $(-1,1)$ của món đồ là một công thức trộn: lấy $-1$ lần hàng thứ nhất của cỗ máy và 1 lần hàng thứ hai. Kết quả là $(-2+2,\,-1+2)=(0,1)$. Hàng $(1,0)$ thì bảo: lấy hàng thứ nhất, để yên như vậy. Mỗi hàng của ma trận bên trái cho biết phải trộn các hàng của ma trận bên phải ra sao.

![Hình 2. Mỗi hàng của món đồ nghề là một công thức trộn các hàng của cỗ máy.](figs/02-vi.svg)

::: {.verse}
**Ba món trong hộp**

| Món đầu đổi chỗ hai hàng,
| Hàng nào cũng vẫn vẹn toàn như xưa.
| Món hai nhân mấy cũng vừa,
| Nhân 0 là mất, xin chừa cho ta.
| Món ba nhân một hàng, và
| Cộng sang hàng khác. Thế là hết ba.
| Lục thêm một lượt nữa. A!
| Chỉ còn một sợi len già nằm co.
:::

## Gặp số 0, rồi đứng nhầm phía

Món thứ hai có một núm vặn để chọn số $c$. Giữa 1 và $-1$ có một cái chốt, nên núm không dừng ở số 0 được. Oliver nghĩ đó là chỗ hỏng, mà trong túi cậu lại sẵn cái giũa. Giũa xong cái chốt, cậu vặn về 0 rồi đem thử với hàng đầu của một cỗ máy cũ không ai dùng. Hàng ấy thành $(0,0)$. Cậu vặn sang 2, sang 5, sang 1000. Hàng ấy vẫn là $(0,0)$.

Cái chốt không hỏng. Hai lần 0 là 0, một nghìn lần 0 cũng là 0. Món nào trong hộp cũng có đường về, và chính vì thế mới được nằm trong hộp. Với $c=0$, món thứ hai trở thành cỗ máy ép ở truyện trước, mà máy ép thì không có cần gạt.

Lát sau Alice được phép đưa món thứ ba cho ông Edmund, và cô gắn vào bên phải cỗ máy chứ không phải bên trái. Bảng có đổi thật, nhưng thứ đổi không phải là các hàng:

$$\begin{pmatrix}2&1\\2&2\end{pmatrix}\begin{pmatrix}1&0\\-1&1\end{pmatrix}=\begin{pmatrix}1&1\\0&2\end{pmatrix}$$

Lần này *cột* thứ nhất bị trừ đi cột thứ hai. Đứng bên phải thì các cột của món đồ là công thức, và công thức ấy trộn các cột, như trong mọi phép nhân ma trận. Vậy quy tắc thật gọn: **đồ nghề ở bên trái làm việc với hàng, ở bên phải làm việc với cột.** Từ giờ ta chỉ cần bên trái.

![Hình 3. Cùng một món đồ, đặt bên trái và bên phải cùng một cỗ máy.](figs/03-vi.svg)

## Tháo máy

Bây giờ ông Edmund bắt tay vào việc. Đích đến là ma trận đơn vị, vì cỗ máy không làm gì thì còn gì để sửa nữa. Trước hết ông biến số ở hàng 2, cột 1 thành 0, rồi đến số ở hàng 1, cột 2. Cuối cùng, ông biến số ở góc trên bên trái thành 1.

| Bước | Món đồ nghề | Cỗ máy còn lại |
|---|---|---|
| Lúc đầu | | $\begin{pmatrix}2&1\\2&2\end{pmatrix}$ |
| 1. Hàng 2 trừ hàng 1 | $E_1=\begin{pmatrix}1&0\\-1&1\end{pmatrix}$ | $\begin{pmatrix}2&1\\0&1\end{pmatrix}$ |
| 2. Hàng 1 trừ hàng 2 | $E_2=\begin{pmatrix}1&-1\\0&1\end{pmatrix}$ | $\begin{pmatrix}2&0\\0&1\end{pmatrix}$ |
| 3. Lấy nửa hàng 1 | $E_3=\begin{pmatrix}\frac12&0\\0&1\end{pmatrix}$ | $\begin{pmatrix}1&0\\0&1\end{pmatrix}$ |

![Hình 4. Qua ba món đồ nghề, cỗ máy chỉ còn lại ma trận đơn vị.](figs/04-vi.svg)

Món mới luôn được đặt vào bên trái, nên món dùng đầu tiên đứng sát cỗ máy. Cả công việc gói trong một dòng:

$$E_3E_2E_1A=I$$

Hãy đọc chậm dòng này, vì ở đây có sẵn một món quà. Nhân ba món đồ thành một ma trận thì ma trận ấy xóa được việc của $A$. Vậy đó *chính là* đường về:

$$A^{-1}=E_3E_2E_1=\begin{pmatrix}1&-\frac12\\-1&1\end{pmatrix}$$

Nhờ đó ta cũng hiểu vì sao bảng đôi $[A\mid I]$, cách tìm nghịch đảo ở truyện trước, lại cho kết quả đúng. Ở nửa trái, các món đồ biến $A$ thành $I$. Ở nửa phải, cũng những món ấy làm việc trên $I$, và để lại $E_3E_2E_1I$, tức là $E_3E_2E_1$. Nửa phải chỉ ghi lại danh sách đồ nghề đã dùng mà thôi.

(Nếu ở góc là số 0, như trong $\begin{pmatrix}0&1\\1&1\end{pmatrix}$, thì không thể dùng số ấy để khử số nào. Lúc ấy nhanh nhất là dùng món thứ nhất, đổi chỗ hai hàng. Lần này thì không cần.)

## Lắp lại

Để lắp máy, ông Edmund làm ngược lại từ cuối lên đầu. Việc nào làm sau cùng thì xóa trước tiên. Ngược với chia đôi là nhân đôi, ngược với trừ đi một hàng là cộng hàng ấy vào:

$$A=\begin{pmatrix}1&0\\1&1\end{pmatrix}\begin{pmatrix}1&1\\0&1\end{pmatrix}\begin{pmatrix}2&0\\0&1\end{pmatrix}=\begin{pmatrix}2&1\\2&2\end{pmatrix}$$

Trên giấy kẻ ô, ta xem được ba món này làm việc, lần lượt từ phải sang trái. Ngôi nhà rộng ra gấp đôi. Sau đó cả nhà trượt sang phải, rồi trượt lên trên. Hình cuối cùng đúng là việc cỗ máy $A$ làm trong một tiếng thình.

![Hình 5. Kéo giãn sang ngang, trượt sang phải, trượt lên trên. Ngôi nhà cuối cùng là kết quả của cả cỗ máy.](figs/05-vi.svg)

Không thừa một con ốc nào, vì con cuối cùng dùng để giữ cái cần gạt. Oliver kéo cần thật nhẹ, và một ngôi nhà lớn đi vào, một ngôi nhà nhỏ đi ra.

Alice thử tháo chính cỗ máy ấy trên giấy, theo một thứ tự khác. Cô bắt đầu bằng cách lấy nửa hàng 1, được $\begin{pmatrix}1&\frac12\\2&2\end{pmatrix}$. Rồi cô lấy hàng 2 trừ 2 lần hàng 1, cuối cùng lấy hàng 1 trừ nửa hàng 2. Vẫn ra ma trận đơn vị, vẫn hết ba món, nhưng không phải ba món lúc nãy. Vậy một cỗ máy có thể tháo ra thành những bộ mảnh ghép khác nhau.

## Những cỗ máy nào lắp được như thế?

Đúng những cỗ máy có đường về, không hơn không kém. Cả hai chiều của câu này đều có lý do.

Nếu cỗ máy là tích của các món đồ nghề, thì món nào cũng xóa được, nên cả tích cũng xóa được, món cuối xóa trước.

Bây giờ lấy một cỗ máy vuông có đường về và bắt đầu tháo. Điều gì có thể khiến ta phải dừng? Ở Chương 2, ta biến đổi cho đến khi mỗi hàng hoặc bắt đầu bằng số 1, hoặc gồm toàn số 0, và các số 1 ấy đi xuống như bậc thang, số nào cũng nằm lui về bên phải so với số 1 ở trên. Bảng vuông mà cuối cùng không có hàng nào toàn số 0 thì hàng nào, cột nào cũng có một số 1 như vậy, nên các số 1 phải nằm trên đường chéo chính. Bên dưới chúng chỉ có số 0. Những số còn lại ở phía trên thì khử bằng món thứ ba, như ông Edmund đã khử số 1 cạnh góc. Thế là ta tới $I$.

Chỉ còn một kết cục khác: gặp một hàng toàn số 0. Cỗ máy có hàng như thế thì ở chỗ ấy lúc nào cũng trả ra 0, đưa gì vào cũng vậy. Vậy có những mũi tên không bao giờ đi ra, chẳng hạn mọi mũi tên mang số 1 ở chỗ ấy. Trong khi đó, cỗ máy có đường về thì cho ra được mọi mũi tên $\mathbf b$: cứ đưa $A^{-1}\mathbf b$ vào, $A$ sẽ biến thành $\mathbf b$, vì $AA^{-1}=I$. Cho nên máy có một hàng toàn số 0 không có đường về. Đồ nghề của ta không gây ra chuyện ấy, vì việc món nào làm cũng xóa được. Vậy lỗi nằm sẵn trong máy từ đầu. Cỗ máy ép trông hiền lành ở truyện trước gặp đúng cảnh này:

$$\begin{pmatrix}1&0\\-2&1\end{pmatrix}\begin{pmatrix}1&2\\2&4\end{pmatrix}=\begin{pmatrix}1&2\\0&0\end{pmatrix}$$

Ông Edmund nhìn hàng dưới, đậy hộp lại và bảo lần này ông không lấy tiền công.

![Hình 6. Bên trái là cỗ máy tháo được đến ma trận đơn vị. Bên phải là máy ép, cuối cùng ra một hàng toàn số 0.](figs/06-vi.svg)

Máy lớn hơn vẫn dùng cái hộp ấy. Với ba hàng, mỗi món đồ là ma trận đơn vị $3\times3$ sửa đi một chút. Số bước nhiều hơn, nhưng đồ nghề vẫn chỉ có ba loại ấy.

![Hình 7. Ba món đồ nghề cho máy ba hàng. Chỉ những số được tô màu là khác ma trận đơn vị.](figs/07-vi.svg)

Biết điều này còn có một cái lợi nữa. Muốn hiểu một tính chất của *mọi* cỗ máy có đường về, nhiều khi chỉ cần xem ba món đồ nghề. Lấy diện tích của một hình trên giấy làm ví dụ. Món thứ nhất lật mặt tờ giấy, diện tích giữ nguyên. Món thứ hai nhân mọi diện tích với $c$ (không kể dấu). Món thứ ba là phép trượt, mà phép trượt không đổi diện tích, cũng như chồng bài bị đẩy xiêu đi thì vẫn chừng ấy giấy. Vậy $A$, ghép từ hai phép trượt và một phép kéo giãn gấp đôi, làm mọi diện tích tăng gấp đôi. Quả thật $ad-bc=2\cdot2-1\cdot2=2$.

## Con đường đã đi

![Hình 8. Từ ba món đồ nghề đến mọi cỗ máy có đường về.](figs/08-vi.svg)

Câu hỏi của Oliver đã có lời đáp. Ba món đồ nghề là đủ cho mọi cỗ máy quay lại được, và sẽ không thừa gì cả, miễn là lúc lắp ta làm ngược lại đúng thứ tự lúc tháo.

::: {.verse}
**Chú tôi tháo đồng hồ**

| Chú tôi tháo đồng hồ,
| Lau từng bánh răng nhỏ,
| Lắp vào, xong đâu đó
| Còn ba cái nằm chờ.
|
| Đồng hồ kêu tích tắc,
| Chạy lùi, có sao đâu!
| Ông Edmund lắp ngược:
| Món tháo cuối, lắp đầu.
|
| Cúi tìm khắp mặt đất
| Xem ốc nào còn rơi,
| Ông nhặt được cái cúc.
| Không thừa gì. Thế thôi.
:::

Cái cúc là cúc áo của ông. Trong lúc ông ngồi khâu lại, Alice đặt hai mảnh ghép cạnh nhau: phép trượt sang phải và phép trượt lên trên. Hai mảnh có cùng những con số, chỉ khác là hàng của mảnh này là cột của mảnh kia. Hàng và cột đổi chỗ cho nhau thì có ý nghĩa gì? Đúng lúc ấy, trong cửa hàng của ông Edmund, hai người thư ký đang cãi nhau về chuyện này.

## Bí mật toán học

> **Ma trận sơ cấp** $E$ là kết quả khi thực hiện một phép biến đổi hàng trên ma trận đơn vị $I$. Có ba loại phép biến đổi hàng: đổi chỗ hai hàng, nhân một hàng với một số $c\ne0$, cộng bội của một hàng vào một hàng khác.
>
> **Trái và phải:** $EA$ là ma trận $A$ sau phép biến đổi hàng ấy. $AE$ là ma trận $A$ sau phép biến đổi cột tương ứng.
>
> **Đường về:** mọi ma trận sơ cấp đều có nghịch đảo, và nghịch đảo cũng là ma trận sơ cấp cùng loại.
>
> **Tháo máy:** nếu $E_k\cdots E_2E_1A=I$ thì $A^{-1}=E_k\cdots E_2E_1$ và $A=E_1^{-1}E_2^{-1}\cdots E_k^{-1}$.
>
> **Những ma trận nào:** ma trận vuông khả nghịch khi và chỉ khi ma trận ấy là tích của các ma trận sơ cấp. Nếu biến đổi hàng mà gặp một hàng toàn số 0 thì ma trận suy biến.

Ở đây $E_1$ là món được dùng đầu tiên, $E_2$ là món thứ hai, $E_k$ là món cuối cùng. Ba dấu chấm thay cho các món ở giữa. Ma trận suy biến là ma trận vuông không có nghịch đảo, còn $\ne$ nghĩa là "khác".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ma trận sơ cấp | Một trong ba món trong hộp xì gà | Viết một phép biến đổi hàng thành ma trận |
| Đem món đồ làm với $I$ | Cỗ máy không làm gì cho thấy món đồ là gì | Tìm các số của một món đồ |
| Trái và phải | Bên trái là hàng, bên phải là cột | Đặt món đồ đúng phía |
| $E_3E_2E_1A=I$ | Món dùng đầu tiên đứng sát cỗ máy | Tiện đường tìm luôn nghịch đảo |
| $A$ là một tích | Một phép kéo giãn và hai phép trượt | Lắp cỗ máy từ những mảnh nhỏ |
| Hàng toàn số 0 | Ông Edmund đậy hộp lại | Nhận ra ma trận suy biến |

## Thử nghĩ xem

1. Hãy tháo cỗ máy $\begin{pmatrix}0&2\\1&3\end{pmatrix}$. Bạn dùng món nào đầu tiên?
2. Dùng $\begin{pmatrix}1&0\\3&1\end{pmatrix}$ rồi dùng $\begin{pmatrix}1&0\\2&1\end{pmatrix}$ thì được gì? Đoán trước, rồi hãy nhân.
3. Oliver bảo: "Không cần món thứ nhất cũng đổi chỗ được hai hàng, chỉ cần hai món kia." Hãy thử với hai hàng $u$ và $v$: cộng hàng 2 vào hàng 1, rồi lấy hàng 2 trừ hàng 1, rồi lại cộng hàng 2 vào hàng 1. Còn thiếu gì nữa?

::: {.answers}
**Đáp án.** 1. Góc trên bên trái là số 0, nên nhanh nhất là đổi chỗ hai hàng trước, được $\begin{pmatrix}1&3\\0&2\end{pmatrix}$. Sau đó lấy nửa hàng 2, rồi lấy hàng 1 trừ 3 lần hàng 2. 2. Cả hai món đều cộng bội của hàng 1 vào hàng 2, trước là 3, sau là 2. Gộp lại là 5: $\begin{pmatrix}1&0\\5&1\end{pmatrix}$. 3. Hai hàng đi từ $u$, $v$ đến $u+v$, $v$, rồi $u+v$, $-u$, rồi $v$, $-u$. Hai hàng đã đổi chỗ, nhưng một hàng bị sai dấu. Dùng món thứ hai nhân hàng 2 với $-1$ là xong. Oliver nói đúng, chỉ có điều dùng món thứ nhất thì nhanh hơn.
:::

## Ghi chú lịch sử

**Một phép quay ghép từ ba phép trượt.** Máy tính quay một tấm hình bằng cách nào? Có một cách chỉ dùng món đồ nghề thứ ba. Với tấm hình ghép từ những chấm nhỏ, phép trượt rất dễ làm, vì chỉ phải đẩy từng hàng chấm sang bên. Trượt ngang, trượt dọc, rồi trượt ngang lần nữa là quay được tấm hình. Alan Paeth viết về cách này trong cuốn *Graphics Gems* năm 1990. Nếu các chấm nhỏ vô cùng thì phép quay sẽ hoàn hảo. Chấm thật thì có bề rộng, nên mép hình hơi lởm chởm.

*Nguồn: "Rotation by Sampling and Shear", tài liệu môn xử lý ảnh, có dẫn A. W. Paeth, "A Fast Algorithm for General Raster Rotation", Graphics Gems, 1990.*
