---
title: Hai thanh gần như là một
form: 2
quote: "Tôi nhẹ như không. Cứ hỏi ai cũng biết."
by: "Một con bướm đêm, đang đậu trên kim của một mặt số"
---

Sổ trực đêm của Xưởng Tối có một cột dành cho ghi chú. Cột ấy để trống lâu đến nỗi người ta đem ra ghi những thứ cần mua ngoài chợ. Hôm nay hai đứa trẻ được phép xem cuốn sổ dưới ánh sáng ban ngày: Alice, hay thắc mắc chuyện vì sao, và Oliver, lúc nào cũng vội về đích trước. Dưới lòng Thung lũng Cỗ Máy thì ánh sáng ban ngày nghĩa là cái đèn tốt nhất.

Có cuốn sổ là vì hai cái tay quay. Ban đêm, bác gác xưởng quay mỗi tay một số vòng, rồi về nhà trước khi mọi người đến. Sáng ra phải có người biết mỗi tay đã quay bao nhiêu vòng. Nhưng chuyện đó thì không ai nhìn thấy được. Người ta chỉ thấy hai mặt số. Bà Dunmirra, đốc công ở đây, nghe tiếng máy là biết hết, chẳng cần đến sổ. Bà đưa sổ cho giáo sư Abel, giáo sư đưa cho Oliver, vì Oliver đã chìa tay ra sẵn.

## Hai mặt số và hai tay quay

Mỗi mặt số treo ở đầu một thanh sắt. Thanh nào cũng tẽ làm hai nhánh, nối xuống cả hai tay quay. Nếu tay quay thứ nhất đi $x$ vòng, tay quay thứ hai đi $y$ vòng, thì hai mặt số chỉ:

$$\begin{gathered}\text{mặt số thứ nhất}=x+y\\ \text{mặt số thứ hai}=x+1{,}01\,y\end{gathered}\qquad A=\begin{pmatrix}1&1\\1&1{,}01\end{pmatrix}$$

![Hình 1. Hai tay quay, hai thanh, hai mặt số. Mỗi thanh tẽ làm hai nhánh, mỗi nhánh nối với một tay quay. Hai thanh làm việc gần như giống hệt nhau.](figs/01-vi.svg)

Trong sổ ghi $2$ và $2$. Oliver làm phép trừ. Hai mặt số bằng nhau, vậy $0{,}01\,y=0$, suy ra $y=0$. Tay quay thứ nhất được hai vòng, tay quay thứ hai không vòng nào. Cho chắc, cậu thay vào thử lại: $2+0=2$, rồi $2+0=2$. Khớp hoàn toàn.

Đúng lúc ấy bác gác xưởng quay lại lấy cái mũ để quên, và bảo rằng đêm qua bác quay mỗi tay một vòng. Nếu vậy thì hai mặt số phải chỉ $2$ và $2{,}01$. Mọi người soi đèn vào mặt số thứ hai. Trên cây kim có một con bướm đêm đang ngủ, và nó đè cây kim xuống đúng một phần trăm.

## Con bướm nặng một vòng

Đọc sai $0{,}01$ thì nghe chẳng có gì to tát. Ta nghĩ kết quả chắc cũng chỉ sai cỡ ấy, chẳng hạn $1{,}01$ thay vì $1$. Oliver cũng nghĩ vậy. Thế nhưng kết quả đúng là $(1;1)$, còn cậu tìm ra $(2;0)$. Alice lập một bảng, xem với những số chỉ khác thì người ta sẽ kết luận ra sao.

| Mặt số thứ nhất | Mặt số thứ hai | Số vòng $x$ | Số vòng $y$ |
|---:|---:|---:|---:|
| 2 | 2 | 2 | 0 |
| 2 | 2,005 | 1,5 | 0,5 |
| 2 | 2,01 | 1 | 1 |
| 2 | 2,02 | 0 | 2 |

Dòng nào cũng tính đúng cả. Nguyên do nằm ở hai thanh sắt. Hai thanh làm việc gần như nhau, nên chỉ còn chênh lệch nhỏ xíu giữa hai mặt số là phân biệt được hai tay quay. Chênh lệch ấy là $0{,}01\,y$, và muốn tìm $y$ thì phải nhân nó với $100$. Sai số nằm trong chênh lệch cũng bị nhân theo. Bác gác xưởng ghi vào cột ghi chú còn trống: "Một con bướm. Cân nặng: một vòng."

Hãy so với cỗ máy ở phòng bên, có mặt số thứ hai chỉ $x-y$. Ở đó, với số vòng $(1;1)$, hai mặt số chỉ $2$ và $0$. Nếu cũng con bướm ấy làm số $0$ thành $-0{,}01$ thì ta tìm được $x=\frac{2-0{,}01}2=0{,}995$ và $y=\frac{2+0{,}01}2=1{,}005$. Sai số không hề lớn lên.

![Hình 2. Mỗi mặt số cho một đường thẳng, kết quả là giao điểm của hai đường. Trong hình, một phần trăm được vẽ thành 0,3, cả ở thanh sắt lẫn ở con bướm, vì vẽ đúng thì không ai phân biệt nổi hai đường. Đường đứt là mặt số thứ hai khi có bướm. Bên trái, giao điểm chạy từ (1; 1) đến tận (2; 0). Bên phải, nó chỉ nhích đi một chút.](figs/02-vi.svg)

## Con số báo trước

Có cách nào biết trước, khi con bướm chưa tới không? Ta cần một con số trả lời câu hỏi "sai số có thể lớn lên bao nhiêu lần". Hãy đo số vòng và số chỉ bằng số lớn hơn trong hai số, bỏ dấu trừ. Khi ấy cỡ của tấm biển là tổng hàng lớn nhất, như ở truyện 13.1, và cỡ này cho biết câu trả lời có thể lớn gấp mấy lần cú đẩy.

Gọi số vòng là $\mathbf x$, số chỉ là $\mathbf b$, ta có $A\mathbf x=\mathbf b$. Muốn đi ngược từ số chỉ về số vòng thì cần ma trận nghịch đảo:

$$A^{-1}=\begin{pmatrix}101&-100\\-100&100\end{pmatrix}$$

Những con số hàng trăm lộ ra ở đây. Nếu số chỉ sai một lượng $\mathbf e$ thì số vòng sai một lượng $A^{-1}\mathbf e$. Vậy sai số của số vòng nhiều nhất gấp $\lVert A^{-1}\rVert=101+100=201$ lần sai số của số chỉ.

Nhưng sai $1$ vòng trên hai vòng là hỏng, còn sai $1$ vòng trên một triệu vòng thì chẳng sao. Điều đáng kể là sai số so với chính con số cần tìm, tức là sai số tương đối. Ta viết hai dòng. Dòng đầu là điều vừa tìm được, dòng sau nói điều tương tự về $\mathbf b=A\mathbf x$:

$$\begin{gathered}\text{sai số của }\mathbf x\le\lVert A^{-1}\rVert\cdot\text{sai số của }\mathbf b\\ \text{cỡ của }\mathbf b\le\lVert A\rVert\cdot\text{cỡ của }\mathbf x\end{gathered}$$

Nhân hai vế trái với nhau, hai vế phải với nhau, rồi chia cho cỡ của $\mathbf x$ và cỡ của $\mathbf b$:

$$\frac{\text{sai số của }\mathbf x}{\text{cỡ của }\mathbf x}\le\lVert A\rVert\,\lVert A^{-1}\rVert\cdot\frac{\text{sai số của }\mathbf b}{\text{cỡ của }\mathbf b}$$

Thừa số đứng trước gọi là **số điều kiện** của tấm biển, viết là $\kappa(A)$, đọc là "kappa của A". Sai số tương đối không thể lớn lên quá bấy nhiêu lần. Tấm biển có $\kappa$ lớn gọi là ma trận **điều kiện xấu**. Với hai thanh sắt, số điều kiện là $2{,}01\cdot201=404{,}01$. Con bướm gây ra sai số tương đối $\frac{0{,}01}{2{,}01}$, chừng nửa phần trăm. Nhân với $404{,}01$ được $2{,}01$, nghĩa là có thể sai tới $201$ phần trăm. Thật ra đã sai $100$ phần trăm, vì $1$ thành $2$. Với cỗ máy phòng bên, $\kappa=2\cdot1=2$, nên nửa phần trăm chỉ có thể thành nhiều nhất một phần trăm.

Không tấm biển nào có số điều kiện dưới $1$. Tấm biển và nghịch đảo của nó dùng liền nhau thì chẳng làm gì cả, mà chẳng làm gì thì có cỡ $1$, nên $1=\lVert AA^{-1}\rVert\le\lVert A\rVert\,\lVert A^{-1}\rVert$.

## Báo động nhầm

Số $0{,}01$ thì Oliver nhìn thấy trước mọi người. Định thức của hai thanh là $1\cdot1{,}01-1\cdot1=0{,}01$. Tấm biển có định thức $0$ thì không có nghịch đảo, vậy định thức gần $0$ hẳn là lời báo động. Cậu định sơn điều ấy lên cửa.

Alice bảo cậu hãy thử vài tấm biển khác đã.

| Tấm biển, viết theo hàng | Định thức | Số điều kiện |
|---|---:|---:|
| $1$, $1$ và $1$, $1{,}01$ | 0,01 | 404,01 |
| vẫn tấm ấy, mọi số đều gấp $100$ lần | 100 | 404,01 |
| $0{,}01$, $0$ và $0$, $0{,}01$ | 0,0001 | 1 |
| $1$, $1$ và $1$, $-1$ | $-2$ | 2 |

Tấm thứ ba làm mọi thứ nhỏ đi một trăm lần, cả số chỉ lẫn sai số, nên chẳng có gì khó đọc hơn trước. Thế mà định thức của nó lại gần $0$ nhất. Tấm thứ hai chính là tấm thứ nhất ghi theo đơn vị phần trăm, và mối nguy vẫn y nguyên. Định thức phụ thuộc vào đơn vị. Số điều kiện thì không, vì $A$ lớn lên một trăm lần thì $A^{-1}$ nhỏ đi một trăm lần.

Oliver vẫn đúng một điều: tấm biển điều kiện xấu là tấm biển gần như không có nghịch đảo. Gần đến mức nào thì số điều kiện cho biết. Hãy đổi cột thứ nhất thành $\frac{200}{201}$ và $\frac{202}{201}$. Khi ấy $\frac{200}{201}\cdot1{,}01=\frac{202}{201}\cdot1$, định thức bằng $0$, và nghịch đảo biến mất. Mỗi hàng chỉ xê dịch $\frac1{201}$, chừng $0{,}005$.

Đổi ít hơn thì chưa đủ. Thật vậy, nếu tấm biển đã đổi $A+E$ không có nghịch đảo thì nó đưa một cú đẩy $\mathbf v$ cỡ $1$ nào đó về vector 0. Khi ấy $A\mathbf v=-E\mathbf v$ có cỡ nhiều nhất là $\lVert E\rVert$. Nhưng $\mathbf v$ lại là $A^{-1}$ tác động lên $A\mathbf v$, nên $1\le201\cdot\lVert E\rVert$, vậy $\lVert E\rVert$ ít nhất là $\frac1{201}$. Chia khoảng cách này cho cỡ $2{,}01$ của tấm biển, ta được $\frac1{404{,}01}$, chính là $1/\kappa(A)$. Với mọi tấm biển có nghịch đảo đều như thế, lý do nằm ở dưới khung cuối truyện.

![Hình 3. Mọi cú đẩy có cỡ không quá 1 lấp đầy hình vuông. Tấm biển phòng bên biến nó thành hình thoi. Hai thanh sắt biến nó thành một dải mỏng đến nỗi trông như một đoạn thẳng.](figs/03-vi.svg)

## Kết quả sai mà vẫn khớp

Oliver còn một điều chưa thông. Đáng lẽ hai mặt số phải chỉ $2$ và $2{,}01$. Cậu đem kết quả sai $(2;0)$ thay vào máy lần nữa, và nhận được $2$ với $2$. So với số chỉ đúng thì chỉ lệch có một phần trăm. Khớp đến thế, sao lại sai đến thế?

Phần còn thiếu khi thay kết quả vào gọi là **phần dư**. Ở đây phần dư là $(0;\ 0{,}01)$. Nó nhỏ vì tấm biển hầu như không nhận ra hai kết quả khác nhau. Từ $(1;1)$ sang $(2;0)$ là đi theo $(1;-1)$, mà tấm biển biến $(1;-1)$ thành $(0;-0{,}01)$. Tay này thêm một vòng, tay kia bớt một vòng, hai mặt số gần như đứng yên. Vậy phần dư nhỏ chỉ bảo đảm sai số nhỏ khi số điều kiện cũng nhỏ.

Nhưng phần dư lại trả lời rất thật thà một câu hỏi khác. Hãy lấy tấm biển có hai hàng $1$, $1$ và $1{,}005$, $1{,}01$. Với số chỉ $2$ và $2{,}01$, kết quả đúng của tấm biển này chính là $(2;0)$, vì $1{,}005\cdot2=2{,}01$. Thế là Oliver đã trả lời đúng một câu hỏi hàng xóm, mà nhà hàng xóm chỉ cách có $0{,}005$. Phải xê dịch tấm biển ít nhất bao nhiêu để một kết quả trở thành đúng, khoảng ấy gọi là **sai số lùi** của kết quả. Đó là cỡ của phần dư chia cho cỡ của kết quả, ở đây là $\frac{0{,}01}2$.

![Hình 4. Tấm biển của hai thanh sắt và hai tấm hàng xóm, chỗ thay đổi tô màu cam. Một tấm không có nghịch đảo, còn với tấm kia thì kết quả sai lại thành đúng.](figs/04-vi.svg)

Nhờ thế mà chia lỗi được công bằng. Nếu một cách tính luôn trả lời đúng một câu hỏi ở sát bên cạnh thì không thể đòi hỏi gì hơn ở cách tính ấy. Phần còn lại là lỗi của câu hỏi, và $\kappa$ đo phần lỗi này.

## Còn lại mấy chữ số

Máy tính thông thường giữ chừng mười sáu chữ số cho mỗi số. Sai số đầu tiên nằm ở chữ số cuối cùng. Số điều kiện $1000$ có thể đẩy sai số ấy lên phía trước ba chỗ, còn $10^8$ thì đẩy lên tám chỗ. Có thể nhớ nôm na: $\kappa$ có bao nhiêu số $0$ thì mất bấy nhiêu chữ số. Hai thanh sắt có $\kappa$ chừng $404$, làm mất từ hai đến ba chữ số. Đến $\kappa=10^{16}$ thì chẳng còn chữ số nào tin được.

![Hình 5. Mười sáu chữ số, và số chữ số còn tin được với ba số điều kiện.](figs/05-vi.svg)

Với tấm biển lớn, người ta không tính hẳn ma trận nghịch đảo để tìm $\kappa$, vì như thế còn tốn công hơn chính việc giải bài toán. Có những phương pháp ước lượng cỡ của $A^{-1}$ chỉ bằng vài cú đẩy thử, ở đây ta tạm tin mà chưa chứng minh.

Vậy gặp $\kappa$ lớn thì làm gì? Giữ thêm chữ số, hoặc đọc cho kỹ hơn, đều có ích. Nhưng cách hay nhất là hỏi một câu khác. Chẳng ai cấm được bướm đêm. Bà Dunmirra bèn cho tháo mặt số thứ hai ra và treo sang chỗ khác, nơi nó chỉ $x-y$. Từ đó, một con bướm nặng nửa phần trăm vòng, và cột ghi chú lại dùng để ghi những thứ cần mua ngoài chợ.

## Con đường đã đi

![Hình 6. Từ một con bướm đến con số báo trước.](figs/06-vi.svg)

::: {.verse}
**Con bướm trong sổ trực**

| Đêm qua có bướm ghé chơi,
|     Đậu trên kim nhỏ nghỉ ngơi một mình.
| Cánh mềm, bướm ngủ lặng thinh,
|     Cây kim khẽ trĩu, vô tình lệch đi.
|
| Sáng ra theo sổ mà ghi:
|     Tay đầu hai lượt, tay nhì thì không.
| Bác quay đủ cả, uổng công,
|     Đứng nghe sổ bảo mình không quay đều.
:::

Con bướm được úp cốc mang ra ngoài rồi bay đi, chẳng biết mình có lỗi gì. Alice thì còn vướng một chỗ. Con bướm chỉ làm sai một số chỉ, còn bản thân tấm biển thì mới bị đổi trong đầu thôi. Nhưng tấm biển có những con số của riêng mình, các trị riêng, quyết định nó kêu thế nào về lâu về dài. Nếu có ai tựa vào tấm biển, các trị riêng có bị xô đi xa như thế không?

## Bí mật toán học

> **Số điều kiện.** Với ma trận vuông $A$ khả nghịch và một chuẩn toán tử, $\kappa(A)=\lVert A\rVert\,\lVert A^{-1}\rVert$. Luôn có $\kappa(A)\ge1$.
>
> **Số chỉ sai và tấm biển sai.** Cho $A\mathbf x=\mathbf b\ne\mathbf 0$ và $(A+E)\mathbf y=\mathbf b+\mathbf e$, với $q=\kappa(A)\frac{\lVert E\rVert}{\lVert A\rVert}<1$. Khi đó
> $$\frac{\lVert\mathbf y-\mathbf x\rVert}{\lVert\mathbf x\rVert}\le\frac{\kappa(A)}{1-q}\left(\frac{\lVert E\rVert}{\lVert A\rVert}+\frac{\lVert\mathbf e\rVert}{\lVert\mathbf b\rVert}\right)$$
>
> **Khoảng cách.** Nếu $\lVert E\rVert<1/\lVert A^{-1}\rVert$ thì $A+E$ khả nghịch. Có một ma trận $E$ với $\lVert E\rVert=1/\lVert A^{-1}\rVert$ mà $A+E$ không khả nghịch.
>
> **Phần dư.** Với $\mathbf r=\mathbf b-A\mathbf y$ ta có $\frac{\lVert\mathbf y-\mathbf x\rVert}{\lVert\mathbf x\rVert}\le\kappa(A)\frac{\lVert\mathbf r\rVert}{\lVert\mathbf b\rVert}$. Khi $\mathbf y\ne\mathbf 0$, ma trận $E$ nhỏ nhất thỏa mãn $(A+E)\mathbf y=\mathbf b$ có chuẩn $\lVert\mathbf r\rVert/\lVert\mathbf y\rVert$.

Cách đọc các ký hiệu: $\mathbf x$ là kết quả đúng, $\mathbf y$ là kết quả tìm được. $E$ là phần thay đổi của tấm biển, $\mathbf e$ là phần thay đổi của số chỉ, và một phân số như $\lVert E\rVert/\lVert A\rVert$ là một thay đổi tương đối. Nếu bản thân tấm biển không sai thì $E=0$, $q=0$, và ta gặp lại công thức trong truyện.

Vì sao có $1-q$? Lấy hai phương trình trừ nhau, còn lại $A(\mathbf y-\mathbf x)=\mathbf e-E\mathbf y$. Do đó $\lVert\mathbf y-\mathbf x\rVert\le\lVert A^{-1}\rVert\,(\lVert\mathbf e\rVert+\lVert E\rVert\,\lVert\mathbf y\rVert)$, mà $\lVert\mathbf y\rVert$ không quá $\lVert\mathbf x\rVert+\lVert\mathbf y-\mathbf x\rVert$. Thế là vế phải có $q\,\lVert\mathbf y-\mathbf x\rVert$. Chuyển nó sang vế trái, ở đó còn $(1-q)\,\lVert\mathbf y-\mathbf x\rVert$, rồi chia.

Ma trận $E$ nhỏ nhất lấy ở đâu ra? Hãy đo bằng số lớn nhất. Muốn $E\mathbf y=\mathbf r$ thì phải có $\lVert E\rVert\ge\lVert\mathbf r\rVert/\lVert\mathbf y\rVert$. Nếu $y_j$ là số lớn nhất của $\mathbf y$ khi bỏ dấu trừ, ta đặt $\mathbf r$ chia cho $y_j$ vào cột $j$ của $E$, mọi chỗ khác đặt $0$. Ma trận $E$ này làm được việc, và dấu bằng xảy ra. Cũng mẹo ấy cho ta tấm biển gần nhất không có nghịch đảo. Lấy cú đẩy $\mathbf v$ cỡ $1$ sao cho $\mathbf y=A^{-1}\mathbf v$ lớn nhất có thể, rồi làm cho $E\mathbf y=-\mathbf v$ theo cách trên. Khi đó $(A+E)\mathbf y=\mathbf 0$. Với các chuẩn toán tử khác, cả hai điều vẫn đúng, ở đây ta tạm tin.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số điều kiện | Con bướm nặng một vòng | Biết sai số tương đối có thể lớn lên mấy lần |
| Hai đường gần như trùng nhau | Giao điểm trượt đi xa | Hiểu vì sao tấm biển điều kiện xấu |
| Định thức | Con số đổi theo đơn vị | Không dùng để báo trước được |
| Khoảng cách tới tấm biển không có nghịch đảo | Một phần 404 | Một ý nghĩa nữa của $\kappa$ |
| Phần dư | Phần còn thiếu khi thay vào | Nhỏ là tốt, miễn là $\kappa$ cũng nhỏ |
| Sai số lùi | Trả lời đúng cho nhà hàng xóm | Đánh giá cách tính, tách khỏi câu hỏi |

## Thử nghĩ xem

1. Một tấm biển có hai hàng $1$, $2$ và $2$, $3$, nghịch đảo của nó có hai hàng $-3$, $2$ và $2$, $-1$. Đo bằng số lớn nhất thì số điều kiện là bao nhiêu?
2. Số chỉ trên hai mặt số của tấm biển ấy là $3$ và $5$, kết quả là $(1;1)$. Nếu một số chỉ sai $0{,}01$ thì kết quả có thể thay đổi nhiều nhất bao nhiêu so với cỡ của nó? Còn nếu số thứ hai là $5{,}01$ thì thật ra thay đổi bao nhiêu?
3. Hãy tìm một tấm biển có định thức $0{,}000001$ và số điều kiện $1$.

::: {.answers}
**Lời giải.** 1. Hai tổng hàng lớn nhất là $5$ và $5$, nên $\kappa=25$. 2. Sai số tương đối của số chỉ là $\frac{0{,}01}5=0{,}002$, nên kết quả thay đổi nhiều nhất $25\cdot0{,}002=0{,}05$, tức là năm phần trăm. Với số chỉ thứ hai là $5{,}01$, nghịch đảo cho phần thay đổi $(0{,}02;\ -0{,}01)$, tức là hai phần trăm. 3. Đặt $0{,}001$ vào hai chỗ trên đường chéo chính và $0$ vào hai chỗ còn lại. Định thức là $0{,}001\cdot0{,}001$. Tấm biển có cỡ $0{,}001$, nghịch đảo có cỡ $1000$, tích của hai cỡ là $1$.
:::

## Ghi chú lịch sử

**Câu chuyện ở sân ga.** Mùa hè năm 1944, Herman Goldstine tình cờ gặp John von Neumann trên sân ga Aberdeen, bang Maryland, và kể cho ông nghe về một cỗ máy tính làm được 333 phép nhân trong một giây. Năm 1947 hai người công bố bài "Numerical inverting of matrices of high order", nói về việc tính nghịch đảo của những ma trận lớn. Họ viết rằng họ muốn xác định độ chính xác và độ ổn định của một phép tính dài "đối với các sai số làm tròn".

*Nguồn: J. J. O'Connor và E. F. Robertson, "Herman Heine Goldstine", MacTutor History of Mathematics, Đại học St Andrews.*

**Người quay tay quay.** Trong chiến tranh, James Wilkinson giải phương trình bằng một cỗ máy tính cơ khí, chạy bằng cách quay một cái tay quay. Tháng 5 năm 1946 ông trở thành trợ lý của Alan Turing ở Phòng Thí nghiệm Vật lý Quốc gia tại London. Về sau, khi làm việc với máy tính điện tử, ông phát triển phép phân tích sai số lùi, và năm 1963 cuốn "Rounding Errors in Algebraic Processes" của ông ra đời.

*Nguồn: J. J. O'Connor và E. F. Robertson, "James Hardy Wilkinson", MacTutor History of Mathematics, Đại học St Andrews.*
