---
title: Buộc đồng hồ vào mũi tên
form: 2
quote: "Kéo ở trong gói. Xin cắt dây cẩn thận."
by: "Mẩu giấy dán ngoài một gói hàng"
---

Đồng hồ đo chỉ biết nhiều hay ít, chẳng biết đi về đâu. Mũi tên chỉ biết đi về đâu, chẳng biết nhiều hay ít. Cả hai nằm trên hai chiếc khay, và không có chuyện gì xảy ra.

Nhận cú đẩy $(x;\ y)$, đồng hồ chỉ $3x+y$. Mũi tên là $(1;\ 2)$. Khay trái trước nay chưa từng đón một vị khách như vậy, cũng chẳng có bộ số nào để chép. Ông giữ quầy bèn tháo sợi dây quanh gói hàng, buộc đồng hồ vào mũi tên, rồi đặt ra quy định cho sợi dây: đồng hồ đo cú đẩy, chỉ bao nhiêu thì bấy nhiêu bản sao của mũi tên được gửi ra.

| Cú đẩy | Đồng hồ chỉ | Thứ đi ra |
|---|:---:|---|
| $(1;\ 0)$ | $3$ | $3\cdot(1;\ 2)=(3;\ 6)$ |
| $(0;\ 1)$ | $1$ | $1\cdot(1;\ 2)=(1;\ 2)$ |
| $(1;\ 1)$ | $4$ | $4\cdot(1;\ 2)=(4;\ 8)$ |
| $(1;\ -3)$ | $0$ | $0\cdot(1;\ 2)=(0;\ 0)$ |

![Hình 1. Đồng hồ đo buộc vào mũi tên. Cú đẩy (1; 1) đi vào, số 4 chạy dọc sợi dây, và bốn bản sao của mũi tên đi ra.](figs/01-vi.svg)

## Cỗ máy ghép từ hai nửa

Thế là một cú đẩy đi vào và một cú đẩy đi ra. Đẩy gấp đôi thì đồng hồ chỉ gấp đôi và số bản sao cũng gấp đôi. Đưa vào một tổng thì nhận về một tổng. Đồng hồ và mũi tên đã thành một cỗ máy tuyến tính. Tấm biển của cỗ máy có hai cột là kết quả của $(1;\ 0)$ và $(0;\ 1)$:

$$\begin{pmatrix}3\cdot1&1\cdot1\\3\cdot2&1\cdot2\end{pmatrix}=\begin{pmatrix}3&1\\6&2\end{pmatrix}$$

Ông giữ quầy nhận ra ngay tấm bảng này. Mỗi số của đồng hồ, $3$ hoặc $1$, được nhân với mỗi số của mũi tên, $1$ hoặc $2$. Đó là một tấm phiếu, với đồng hồ ở khay trái và mũi tên ở khay phải, chỉ có điều đã bị lật:

$$\text{phiếu}\ \begin{pmatrix}3&6\\1&2\end{pmatrix}\qquad\text{tấm biển}\ \begin{pmatrix}3&1\\6&2\end{pmatrix}$$

Trên phiếu, mỗi hàng ứng với một số của đồng hồ. Trên tấm biển, mỗi cột ứng với một số của đồng hồ.

Vậy đồng hồ đo cũng có quyền nằm trên khay. Ở Chương 3 ta đã biết rằng các đồng hồ đo dành cho những cú đẩy của không gian $V$ cộng được với nhau và nhân được với một số, nên chúng làm thành một không gian riêng, không gian đối ngẫu $V^*$. Chiếc khay chỉ đòi hỏi có thế. Nếu $\alpha$ là một đồng hồ đo trên $V$ và $\mathbf w$ là một mũi tên của $W$ thì cặp này có tấm phiếu $\alpha\otimes\mathbf w$, và ta coi tấm phiếu ấy là cỗ máy đưa $\mathbf v$ tới $\alpha(\mathbf v)\,\mathbf w$.

Cỗ máy như thế rất hẹp. Đẩy vào thứ gì thì kết quả cũng nằm trên đường thẳng qua $(1;\ 2)$. Còn những cú đẩy mà đồng hồ chỉ $0$ thì mất hẳn.

![Hình 2. Bên trái là các cú đẩy: trên mỗi đường xám, đồng hồ chỉ cùng một số. Bên phải là các kết quả: tất cả nằm trên một đường thẳng. Cú đẩy nào và kết quả nấy có cùng một màu.](figs/02-vi.svg)

## Buộc mấy lần thì thành một cỗ máy?

Phần lớn các cỗ máy không hẹp đến vậy. Tấm biển có hai hàng $1;\ 4$ và $2;\ 3$ đưa $(1;\ 0)$ tới $(1;\ 2)$ và đưa $(0;\ 1)$ tới $(4;\ 3)$, mà hai mũi tên này nằm trên hai đường thẳng khác nhau. Một lần buộc thì không thể đủ. Hai lần thì đủ. Một chiếc đồng hồ chỉ xem số thứ nhất của cú đẩy, ta buộc vào cột thứ nhất. Chiếc kia chỉ xem số thứ hai, ta buộc vào cột thứ hai.

$$\begin{pmatrix}1&4\\2&3\end{pmatrix}=\begin{pmatrix}1&0\\2&0\end{pmatrix}+\begin{pmatrix}0&4\\0&3\end{pmatrix}$$

![Hình 3. Tháo cỗ máy ra từng cột. Mỗi cột là một mũi tên, buộc với chiếc đồng hồ xem con số ở đúng vị trí ấy.](figs/03-vi.svg)

Tấm biển nào cũng làm được như thế, mỗi cột một lần buộc. Vậy khi số chiều hữu hạn, mỗi cỗ máy tuyến tính là một tổng của những cặp đã buộc. Một bên là các tấm phiếu của đồng hồ với mũi tên, một bên là các cỗ máy: hai thế giới ấy khớp nhau tới mức nào? Quy tắc "buộc lại với nhau" tuyến tính theo từng nửa, nên lời hứa trên tường biến quy tắc ấy thành một ánh xạ tuyến tính từ các tấm phiếu tới các cỗ máy. Gọi $\mathbf f_i$ là một vector trong cơ sở của $W$. Ở Xưởng, vector như thế gọi là một thanh, vì người ta dùng nó để đo. Chiếc đồng hồ chỉ đúng số thứ $j$ của cú đẩy, buộc vào thanh $\mathbf f_i$, cho tấm biển có đúng một số $1$ ở hàng $i$, cột $j$. Bên này, các tấm phiếu ấy là một cơ sở. Bên kia, các tấm biển ấy cũng là một cơ sở. Vậy hai bên khớp nhau hoàn toàn: mỗi cỗ máy từ $V$ tới $W$ có đúng một tấm phiếu trong $V^*\otimes W$, và mỗi tấm phiếu là một cỗ máy.

Nhiều khi không cần buộc đủ số cột. Theo truyện 11.3, số lần ít nhất là hạng của bảng, và đó chính là hạng của cỗ máy. Nhờ thế có thể đỡ tốn rất nhiều giấy. Một tấm biển cỡ $40$ có $1600$ con số. Nếu hạng của tấm biển chỉ là $3$ thì ba đồng hồ và ba mũi tên nói được đúng chừng ấy điều bằng $3\cdot(40+40)=240$ con số. Phân tích giá trị kỳ dị ở quyển A1, Chương 13, là một tổng thuộc loại này cho các tấm biển thực. Tổng ấy dùng số lần buộc ít nhất, và các mũi tên trong đó đôi một vuông góc.

Với những kệ hàng dài vô tận thì phải cẩn thận. Hãy lấy cỗ máy không thay đổi gì, trên không gian của mọi đa thức. Một tổng gồm năm lần buộc thì chỉ gửi ra được các tổ hợp của năm đa thức. Trong khi đó, cỗ máy không thay đổi gì phải gửi ra $1,x,x^2,x^3,x^4$ và $x^5$, tức là sáu đa thức độc lập tuyến tính. Năm lần là thiếu, và số lần hữu hạn nào khác cũng thiếu theo cách ấy. Vậy nếu kệ của $V$ và kệ của $W$ đều dài vô tận thì chỉ những cỗ máy có hạng hữu hạn mới có phiếu. Nếu một trong hai kệ hữu hạn thì máy nào cũng có phiếu.

::: {.verse}
**Bao nhiêu và về đâu**

| Mũi tên thuộc đường đi,
| Bao nhiêu bước chẳng rõ.
| Đồng hồ đếm giỏi ghê,
| Hỏi đường thì chịu đó.
|
| Có sợi dây buộc lại
| Thành đôi bạn đồng hành.
| Đồng hồ đo rồi nhắn,
| Mũi tên nghe, bước nhanh.
|
| Kim chỉ ba, ba bước.
| Kim chỉ một, một thôi.
| Kim nằm yên số 0:
| Mũi tên cứ việc ngồi.
:::

## Đồng hồ đo chính mũi tên của mình

Oliver uốn cong sợi dây cho tới khi mũi tên chĩa vào chính chiếc đồng hồ của mình. Kim nhích tới $3\cdot1+1\cdot2=5$.

Hỏi thế có hợp lệ không? Tấm phiếu đâu nhớ hai nửa của mình. Đồng hồ $6x+2y$ với mũi tên $(\tfrac12;\ 1)$ cũng cho đúng tấm biển ấy, vì số $2$ đã bước qua mặt quầy. Lần này kim chỉ $6\cdot\tfrac12+2\cdot1=5$, vẫn là $5$. Không thể khác được, vì quy tắc "cho đồng hồ đo mũi tên" tuyến tính theo từng nửa. Theo lời hứa, đó là một đồng hồ đo dành cho các tấm phiếu, và đồng hồ này không nhìn thấy người ta đã dùng cặp nào. Quy tắc ấy gọi là **phép co**.

Tìm số $5$ trên tấm biển cũng chẳng khó. Hai tích $3\cdot1$ và $1\cdot2$ nằm trên đường chéo chính, $3+2$. Nếu cỗ máy là một tổng thì ta cộng các số đo. Tấm biển có hai hàng $1;\ 4$ và $2;\ 3$ do hai lần buộc làm ra. Đồng hồ thứ nhất đo được $1$ từ mũi tên $(1;\ 2)$ của mình, đồng hồ thứ hai đo được $3$ từ $(4;\ 3)$, và $1+3=4$ cũng là tổng trên đường chéo chính của tấm biển ấy. Vậy phép co chính là **vết** mà ta đã quen.

![Hình 4. Sợi dây uốn thành vòng. Không cú đẩy nào đi vào, không cú đẩy nào đi ra, và chỉ còn lại một con số.](figs/04-vi.svg)

Giờ thì có một điều mà ở quyển A1 phải tính mới biết, còn ở đây nhìn là thấy. Đồng hồ đo mũi tên thì không cần ai chọn thanh đo. Vậy vết không thể phụ thuộc vào các thanh. Ta thử đo bằng hai thanh $(1;\ 0)$ và $(1;\ 1)$ thay cho hai thanh cũ. Cỗ máy đưa thanh thứ nhất tới $(3;\ 6)=-3\,(1;\ 0)+6\,(1;\ 1)$ và đưa thanh thứ hai tới $(4;\ 8)=-4\,(1;\ 0)+8\,(1;\ 1)$. Cả bốn con số trên tấm biển đều mới, riêng tổng trên đường chéo chính thì không:

$$\begin{pmatrix}3&1\\6&2\end{pmatrix}\ \longrightarrow\ \begin{pmatrix}-3&-4\\6&8\end{pmatrix}\qquad 3+2=-3+8=5$$

Dĩ nhiên đồng hồ phải đo được thứ đi ra. Nếu cỗ máy nhận cú đẩy có hai số mà gửi ra cú đẩy có ba số thì sợi dây không khép lại được, và không có vết.

## Chiếc đồng hồ ở giữa

Dây còn thừa, nên hai bạn buộc thêm một cặp nữa, đồng hồ $x+y$ với mũi tên $(1;\ -1)$, rồi cho thứ ra khỏi máy thứ nhất đi thẳng vào máy thứ hai. Với cú đẩy $(1;\ 0)$, đồng hồ thứ nhất chỉ $3$, và $(3;\ 6)$ đi tiếp sang cỗ máy thứ hai. Đồng hồ ở đó chỉ $9$, và $(9;\ -9)$ đi ra.

Có một cách ngắn hơn. Ở quãng giữa, chỗ mà người ngoài không nhìn vào, đồng hồ thứ hai gặp mũi tên của cỗ máy thứ nhất. Đồng hồ đo được $1+2=3$, một lần là xong. Chỉ còn lại đồng hồ đầu tiên, mũi tên cuối cùng và con số $3$ ấy:

$$\begin{pmatrix}1&1\\-1&-1\end{pmatrix}\begin{pmatrix}3&1\\6&2\end{pmatrix}=3\cdot\begin{pmatrix}3&1\\-3&-1\end{pmatrix}$$

![Hình 5. Hai cỗ máy nối tiếp nhau. Đồng hồ của máy sau đo mũi tên của máy trước, và ở giữa chỉ còn một con số.](figs/05-vi.svg)

Người ta nhân hai tấm biển theo kiểu quen thuộc cũng vì thế. Tấm biển của máy thứ hai đứng bên trái, tấm biển của máy thứ nhất đứng bên phải. Cắt tấm biển trái thành các hàng, cắt tấm biển phải thành các cột. Mỗi hàng là một đồng hồ, mỗi cột là một mũi tên, và ở quãng giữa, mỗi đồng hồ đo từng mũi tên một. Hàng $(1;\ 1)$ đo cột $(3;\ 6)$ được $3+6=9$, và $9$ nằm ở góc trên bên trái của tích. "Hàng nhân cột" là một phép co.

## Euclid và cái vòng

Cỗ máy nằm trên sợi dây giống như một hạt cườm có hai đầu. Xâu hai hạt rồi nối hai đầu dây, ta được một cái vòng, trên vòng có hai số đo. Đồng hồ thứ hai đo được $3$ từ mũi tên thứ nhất, còn đồng hồ thứ nhất đo được $3\cdot1+1\cdot(-1)=2$ từ mũi tên thứ hai. Cả vòng cho $3\cdot2=6$. Trên vòng ấy, máy nào đứng trước? Cái vòng không có chỗ bắt đầu, nên không ai nói được. Gọi $T$ là cỗ máy thứ nhất và $S$ là cỗ máy thứ hai. Tấm biển vừa viết ở trên là $ST$, tức là $T$ trước, $S$ sau, và vết bằng $9-3=6$. Đổi lại thứ tự thì $TS$ là

$$\begin{pmatrix}3&1\\6&2\end{pmatrix}\begin{pmatrix}1&1\\-1&-1\end{pmatrix}=\begin{pmatrix}2&2\\4&4\end{pmatrix}$$

với vết $2+4=6$. Hai tấm biển khác nhau mà cái vòng chỉ có một. Nếu mỗi cỗ máy là một tổng, thì điều này xảy ra với từng cặp buộc của máy này cùng từng cặp buộc của máy kia. Vậy $\operatorname{tr}(ST)=\operatorname{tr}(TS)$ với mọi cặp máy có số chiều hữu hạn mà máy này nhận được thứ máy kia gửi ra và ngược lại.

Con mèo Euclid ngắm sợi dây đã được một lúc. Ông giữ quầy xâu ba hạt: $A$ là đồng hồ $y$ buộc vào $(1;\ 0)$, $B$ là đồng hồ $x$ buộc vào $(0;\ 1)$, và $C$ là đồng hồ $x$ buộc vào $(1;\ 0)$. Euclid lấy chân khều cái vòng. Các hạt chạy vòng quanh, các số đo vẫn y nguyên. Rồi Euclid nhảy lên, dây đứt, và Oliver xâu lại, vớ được hạt nào thì xâu hạt ấy.

| Thứ tự | Ba số đo trên vòng | Vết |
|---|:---:|:---:|
| $ABC$, $BCA$, $CAB$ | $1\cdot1\cdot1$ | $1$ |
| $BAC$, $ACB$, $CBA$ | $1\cdot0\cdot0$ | $0$ |

Ở vòng đầu, $A$ đo mũi tên của $B$, $B$ đo mũi tên của $C$, và $C$ đo mũi tên của $A$. Ở vòng sau, $B$ đo mũi tên của $A$ và vẫn thấy số $1$. Nhưng lần này $A$ đo $(1;\ 0)$ của $C$, mà đồng hồ $y$ thì chỉ $0$. Xoay cái vòng thì được, đổi thứ tự các hạt thì không. Hai hạt trên một vòng chỉ có một thứ tự. Ba hạt thì có hai.

![Hình 6. Số nằm giữa hai hạt là số đo mà đồng hồ của hạt này nhận được từ mũi tên của hạt kế tiếp, theo chiều kim đồng hồ.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Con đường của truyện này.](figs/07-vi.svg)

Sáng thứ Hai, cây kim quay một phần tư vòng bị gửi trả, chính là cây kim cứ bốn nhịp thì về chỗ cũ. Khách hàng viết rằng cỗ máy này đáng thất vọng. Máy chẳng có vector riêng nào, không giữ nguyên lấy một đường thẳng, vậy nhờ sửa giúp. Có điều, không được đổi một chữ số nào trên tấm biển. Sửa một cỗ máy mà không động vào máy thì sửa kiểu gì đây?

## Bí mật toán học

> Cho $V$ và $W$ là hai không gian vector trên trường $F$, đều có số chiều hữu hạn.
>
> **Ánh xạ là tensor:** $V^*\otimes W\cong\operatorname{Hom}(V,W)$. Tensor thuần $\alpha\otimes\mathbf w$ ứng với ánh xạ $\mathbf v\mapsto\alpha(\mathbf v)\,\mathbf w$. Số ít nhất các tensor thuần cần cho một ánh xạ là hạng của ánh xạ ấy.
>
> **Phép co** là ánh xạ tuyến tính $V^*\otimes V\to F$ với $\alpha\otimes\mathbf v\mapsto\alpha(\mathbf v)$. Với ánh xạ $T:V\to V$, phép co cho **vết** $\operatorname{tr}T=\sum a_{ii}$, trong mọi cơ sở.
>
> **Hợp của hai ánh xạ** là phép co trên không gian ở giữa: trước là $\alpha\otimes\mathbf w$, sau là $\gamma\otimes\mathbf u$, thì được $\gamma(\mathbf w)\;\alpha\otimes\mathbf u$.
>
> **Trên vòng:** $\operatorname{tr}(ST)=\operatorname{tr}(TS)$ và $\operatorname{tr}(ABC)=\operatorname{tr}(BCA)=\operatorname{tr}(CAB)$. Nói chung $\operatorname{tr}(ABC)\ne\operatorname{tr}(BAC)$.
>
> Nếu cả $V$ và $W$ đều có số chiều vô hạn thì chỉ các ánh xạ có hạng hữu hạn mới đến từ tensor.

Cách đọc các ký hiệu: $\alpha$ và $\gamma$ là đồng hồ đo, tức là phiếm hàm tuyến tính. $V^*$ là không gian mọi đồng hồ đo trên $V$. $\operatorname{Hom}(V,W)$ là không gian mọi ánh xạ tuyến tính từ $V$ tới $W$. Trong một tích như $ST$, cỗ máy bên phải làm việc trước.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\alpha\otimes\mathbf w$ | Đồng hồ đo buộc vào mũi tên | Các cỗ máy có hạng $1$ |
| Tổng của các cặp buộc | Tháo tấm biển ra từng cột | Mọi cỗ máy, khi số chiều hữu hạn |
| Số lần buộc ít nhất | Ba đồng hồ cho tấm biển cỡ $40$ | Hạng, và đỡ tốn giấy |
| Phép co | Đồng hồ đo mũi tên của mình | Tìm vết mà không cần chọn thanh |
| Hợp của hai máy | Chiếc đồng hồ ở giữa | Vì sao hàng gặp cột |
| Cái vòng | Euclid được khều cái vòng, nhưng cấm nhảy | $\operatorname{tr}(ST)=\operatorname{tr}(TS)$ |

## Thử nghĩ xem

1. Đồng hồ $x+2y$ buộc vào mũi tên $(3;\ -1)$. Tấm biển là gì, và vết bằng bao nhiêu?
2. Với các cú đẩy có ba số, cỗ máy không thay đổi gì cần ít nhất bao nhiêu lần buộc?
3. Alice đi tìm hai tấm biển thực $S$ và $T$ cỡ $2$ sao cho $ST-TS$ là tấm biển không thay đổi gì. Cô có tìm được không?

::: {.answers}
**Lời giải.** 1. Hai cột là $1$ lần và $2$ lần mũi tên, nên hai hàng là $3;\ 6$ và $-1;\ -2$. Đồng hồ đo được $3+2\cdot(-1)=1$ từ mũi tên của mình, khớp với $3-2=1$ trên đường chéo chính. 2. Ba lần. Thứ gì đi vào cũng phải đi ra nguyên vẹn, mà hai lần buộc chỉ tới được không gian sinh bởi hai mũi tên. 3. Không. $ST$ và $TS$ có cùng vết, nên vết của $ST-TS$ là $0$. Tấm biển không thay đổi gì thì có vết bằng $2$.
:::

## Ghi chú lịch sử

**Vector thứ hai và vector thứ ba.** Gibbs gọi hai vector viết cạnh nhau là một "dyad", và gọi tổng của các dyad là một "dyadic". Ở mục 115 của tập bài giảng in cho sinh viên, ông đặt một dấu nhân vào giữa mỗi dyad để được một con số, và nói rằng con số ấy không phụ thuộc vào cách viết dyadic. Mục 116 chính là chiếc đồng hồ ở giữa: tích của hai dyad gồm vector thứ nhất và vector thứ tư, nhân với tích vô hướng của vector thứ hai và vector thứ ba.

*Nguồn: J. W. Gibbs, "Elements of Vector Analysis", các mục 115 và 116, trong The Scientific Papers of J. Willard Gibbs, tập 2, 1906.*

**Dấu vết của một cỗ máy.** Từ tiếng Anh "trace" vốn là một từ dịch. Người Đức gọi con số ấy là "die Spur", có họ với từ tiếng Anh "spoor" chỉ dấu chân thú. Năm 1922, khi dịch cuốn sách của Hermann Weyl về không gian, thời gian và vật chất, H. L. Brose viết "the trace (spur) of a matrix". Một số tác giả viết tiếng Anh lại thích từ tiếng Đức hơn. Đến năm 1956, A. C. Aitken vẫn viết "spur or trace" và ký hiệu là sp. Từ "vết" trong tiếng Việt cũng mang đúng nghĩa ấy.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (T)", MacTutor, Đại học St Andrews.*
