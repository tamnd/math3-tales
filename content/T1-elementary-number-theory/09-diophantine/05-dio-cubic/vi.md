---
title: Một hình vuông, số hai và một khối lập phương
form: 2
quote: "Ai cũng khen khối lập phương. Chẳng ai hỏi thăm khối gỗ nằm chính giữa."
by: "Khối gỗ nằm chính giữa"
---

Khối lập phương thì không chạy trên bàn cho ai đuổi, và con mèo Euclid cũng chẳng buồn thử. Mèo ngồi xuống cạnh đống khối gỗ mà liếm chân. Thế là Oliver phải tự đi tìm cái tiếp theo. Cậu có một hình vuông hai mươi lăm khối, thêm hai khối nữa thì thành khối lập phương hai mươi bảy. Bây giờ cậu dỡ khối lập phương cạnh bốn ra, để riêng hai khối, rồi thử xếp sáu mươi hai khối còn lại thành hình vuông. Cậu dựng khối cạnh năm, cạnh sáu, cạnh bảy. Dựng xong khối cạnh mười thì trong nhà hết sạch khối gỗ, mà mèo cũng chẳng thấy đâu. (Người ta tìm được nó ở bên trong, đang ngủ. Khối cạnh mười ấy hơi rộng rãi thì phải.)

Có hình vuông nào khác thêm hai khối thì thành khối lập phương không, hay chỉ có mỗi cái này?

## Cuộc tìm kiếm dài

Gọi cạnh hình vuông là $y$, cạnh khối lập phương là $x$. Ta đang tìm những số nguyên thỏa mãn

$$y^2+2=x^3.$$

Cô bé Alice ghi lại xem Oliver đã đến gần được chừng nào.

![Hình 1. Hình vuông 25 khối và thêm 2 khối nữa thành khối lập phương 27.](figs/01-vi.svg)

| Cạnh khối lập phương | Bớt đi 2 khối còn | Bình phương gần nhất | Trục trặc ở đâu |
|---:|---:|---:|---|
| 2 | 6 | 4 | thừa 2 |
| 3 | 25 | 25 | không trục trặc |
| 4 | 62 | 64 | thiếu 2 |
| 5 | 123 | 121 | thừa 2 |
| 6 | 214 | 225 | thiếu 11 |
| 7 | 341 | 324 | thừa 17 |
| 8 | 510 | 529 | thiếu 19 |
| 9 | 727 | 729 | thiếu 2 |
| 10 | 998 | 1024 | thiếu 26 |

Độ lệch lúc lớn lúc nhỏ. Đến cạnh chín thì lại chỉ lệch có hai khối. Nhưng các bình phương lớn đứng cách nhau rất xa. Từ $1000^2$ đến $1001^2$ là $2001$ bước, nên càng về sau càng khó trúng. Oliver kết luận rằng mười khối lập phương là đủ rồi. Chúng tôi cho máy tính thử tiếp đến cạnh $10\,000$, và máy cũng không thấy gì. Xem ra mọi chuyện đã xong.

Chưa xong đâu. Ta xoay câu hỏi đi một chút. Lần này các khối gỗ được thêm vào khối lập phương, và có mười bảy khối: khi nào $x^3+17$ là bình phương? (Ở đây $x$ có thể là số âm.) Máy tìm được $x=-2,-1,2,4,8,43,52$. Sau đó thì đến một trăm không có gì, đến một nghìn không có gì, đến năm nghìn vẫn không có gì. Thế rồi:

$$5234^3+17=378661^2$$

Ai dừng ở năm nghìn thì yên trí, mà lại sai. Cứ dò thì có thể gặp một nghiệm. Nhưng phía sau con số cuối cùng đã thử còn gì nữa không thì việc dò tìm không bao giờ nói được. Muốn biết điều ấy, ta cần một lý do.

![Hình 2. Những cạnh x mà x³ + 17 là bình phương. Bảy nghiệm chen nhau ở đầu bên trái, nghiệm thứ tám đứng tít đằng xa. Người ta đã biết là không có nghiệm thứ chín, nhưng chứng minh thì quá khó đối với câu chuyện này.](figs/02-vi.svg)

## Một con số chưa từng có

Biết một tích là số lập phương thì ta suy ra được nhiều điều, lát nữa ta sẽ thấy. Nhưng $y^2+2$ lại là một tổng. Với các số thông thường, nó không tách được thành hai thừa số có chứa $y$. Vậy nên giáo sư Abel đón về nhà một con số mới. Số ấy viết là $\sqrt{-2}$, và ta chỉ đòi nó một điều: bình phương lên thì bằng $-2$. Mọi thứ khác vẫn tính như thường. Các số mới có dạng $a+b\sqrt{-2}$, trong đó $a$ và $b$ là số nguyên, chẳng hạn

$$(1+\sqrt{-2})^2=1+2\sqrt{-2}-2=-1+2\sqrt{-2}.$$

Và bây giờ tổng kia tách được thành hai thừa số, vì các phần ở giữa khử lẫn nhau:

$$(y+\sqrt{-2})(y-\sqrt{-2})=y^2+2=x^3$$

Ta cũng cần một thước đo độ lớn cho các số mới. **Chuẩn** của $a+b\sqrt{-2}$ là con số thông thường $a^2+2b^2$. Chuẩn có một tính chất hay: chuẩn của một tích bằng tích các chuẩn. (Chuẩn là tích của số ấy với người anh em sinh đôi $a-b\sqrt{-2}$, mà anh em sinh đôi của một tích thì bằng tích của các anh em sinh đôi.) Vì thế $1+\sqrt{-2}$ có chuẩn $3$, còn bình phương của nó có chuẩn $1+2\cdot4=9$.

## Vì sao mỗi thừa số đều là lập phương

Hãy nhìn một số lập phương thông thường, $216=6^3$. Mỗi thừa số nguyên tố của nó có mặt đúng ba lần: $2,2,2,3,3,3$. Giờ ta chia sáu số ấy vào hai cái giỏ, sao cho hai giỏ không có số nguyên tố nào chung. Khi ấy mọi số hai phải vào cùng một giỏ, và mọi số ba cũng vậy. Trong mỗi giỏ, các số nguyên tố đi thành bộ ba, nên giỏ nào cũng cho một số lập phương: $8\cdot27$. Nếu hai giỏ có số nguyên tố chung thì có thể hỏng. $8=4\cdot2$ là số lập phương, mà $4$ không phải, $2$ cũng không phải.

![Hình 3. Các thừa số nguyên tố của 216 trong hai cái giỏ. Hai giỏ không có số nguyên tố chung thì giỏ nào cũng đựng một số lập phương. Số 8 cho thấy khi có số chung thì hỏng ra sao.](figs/03-vi.svg)

Hai thừa số $y+\sqrt{-2}$ và $y-\sqrt{-2}$ của chúng ta có ước chung không? Trước hết, $y$ là số lẻ. Bởi nếu $y$ chẵn thì $y^2+2$ chia cho $4$ dư $2$, trong khi lập phương của một số chẵn lại chia hết cho $4$. Mà ước chung thì cũng là ước của hiệu $2\sqrt{-2}$, có chuẩn $8$. Vậy chuẩn của ước chung là ước của $8$. Nó cũng là ước của chuẩn của thừa số thứ nhất, tức là $y^2+2$, một số lẻ. Chỉ còn lại chuẩn $1$, và chỉ $1$ với $-1$ có chuẩn ấy. Hai thừa số không có gì chung, nên mỗi thừa số phải là một số lập phương. (Thừa số $-1$ không gây phiền gì, vì chính $-1$ là lập phương của $-1$.)

$$y+\sqrt{-2}=(a+b\sqrt{-2})^3$$

Lấy lựa chọn nhỏ nhất, $a=b=1$. Bình phương của nó ta đã có rồi. Nhân thêm một lần nữa với $1+\sqrt{-2}$ thì được $-5+\sqrt{-2}$. Chuẩn của số này là $25+2=27$. Đây rồi, khối lập phương của Oliver! Số $1+\sqrt{-2}$ có chuẩn $3$, nên tích của ba số như thế có chuẩn $3\cdot3\cdot3=27$.

Thế còn những số khác? Ta nhân ra trong trường hợp tổng quát, trước hết là bình phương:

$$(a+b\sqrt{-2})^2=(a^2-2b^2)+2ab\sqrt{-2}$$

Giờ nhân thêm một lần nữa với $a+b\sqrt{-2}$. Đứng trước căn là $(a^2-2b^2)\cdot b$ và $2ab\cdot a$, cộng lại là $3a^2b-2b^3$. Phần không có căn là $(a^2-2b^2)\cdot a$ và $2ab\cdot b\cdot(-2)$, cộng lại là $a^3-6ab^2$. Vậy

$$(a+b\sqrt{-2})^3=(a^3-6ab^2)+(3a^2b-2b^3)\sqrt{-2}.$$

Số này phải là $y+\sqrt{-2}$, tức là có đúng một $\sqrt{-2}$. Vậy $y=a^3-6ab^2$ và $3a^2b-2b^3=1$, hay là

$$b\,(3a^2-2b^2)=1.$$

Tích của hai số nguyên chỉ bằng $1$ khi cả hai cùng bằng $1$ hoặc cùng bằng $-1$. Với $b=1$ ta cần $3a^2=3$, vậy $a=1$ hoặc $a=-1$. Với $b=-1$ ta cần $3a^2=1$, và điều đó không thể xảy ra. Chỉ có hai lựa chọn. Chúng cho $y=1-6=-5$ và $y=-1+6=5$, và cả hai lần $x$ đều bằng $3$. Không cần dò đến tận cùng mọi con số. Câu hỏi vô tận đã co lại thành một tích bằng một.

![Hình 4. Giá trị của b(3a² − 2b²) với a và b nhỏ. Nó phải bằng 1, và điều đó chỉ xảy ra hai lần.](figs/04-vi.svg)

::: {.verse}
**Oliver xếp khối**

| Lập phương xếp khối cạnh ba,
| Bớt hai, trải xuống hóa ra năm hàng.
| Bốn thì xếp dở xếp dang,
| Muốn vuông cạnh tám còn mang nợ hai.
| Cạnh năm xếp đủ rộng dài,
| Vuông mười một cạnh, còn hai ngoài rìa.
| Cạnh mười xếp đến tận khuya,
| Nhìn quanh chẳng thấy mèo kia nằm đây.
| Cả chồng khối gỗ lặng ngay,
| Có riêng một khối ngáy say khò khò.
:::

## Bước không ai được bỏ qua

Có một câu ở trên nói hơi vội. "Mọi số hai phải vào cùng một giỏ" chỉ chắc chắn khi mỗi số chỉ phân tích ra thừa số nguyên tố theo một cách. Với các số thông thường thì đúng vậy. Nhưng ai đã hứa điều đó thay cho các số mới?

Hãy làm lại y như thế với $26$ khối thay cho hai, $y^2+26=x^3$, và với $\sqrt{-26}$. Cách làm chạy trơn tru, không vấp chỗ nào. Từ $b(3a^2-26b^2)=1$ nó tìm ra $b=1$ và $a=3$ hoặc $a=-3$, từ đó $y=207$ và $x=35$. Kết quả ấy đúng, $207^2+26=35^3$. Nhưng một đứa trẻ cũng thấy còn một nghiệm nữa: $1+26=27$. Cách làm này đã bỏ sót đúng cái nghiệm nhỏ nhất! Vì sao? Hãy nhìn hai cách phân tích $27$:

$$27=3\cdot3\cdot3=(1+\sqrt{-26})(1-\sqrt{-26})$$

Không mảnh nào trong số này tách nhỏ hơn được nữa. (Muốn tách thì phải có mảnh mang chuẩn $3$ hoặc $9$. Ở đây không số nào có chuẩn $3$, còn chuẩn $9$ thì chỉ có $3$ và $-3$, mà chúng không phải là ước của $1+\sqrt{-26}$.) Vậy những cái giỏ ở đây không giống giỏ ta quen, và $1+\sqrt{-26}$ không phải là số lập phương, dù hai thừa số chẳng có gì chung.

Còn với $\sqrt{-2}$ thì sao? Ở đó thì yên tâm, và lý do có thể vẽ ra được. Ta đặt các số $a+b\sqrt{-2}$ lên một cái lưới, $a$ sang phải, $b$ lên cao, hàng nọ cách hàng kia $\sqrt2$. Khi chia một số cho số khác, kết quả rơi vào đâu đó trong lưới. Ta lấy mắt lưới gần nhất làm thương. Nếu mắt ấy luôn cách kết quả chưa đến $1$ thì số dư nhỏ hơn số chia. Khi đó ta chia tiếp được, hết lần này đến lần khác, như Euclid đã làm với số thông thường (ông Euclid người Hy Lạp, không phải con mèo), cho đến khi ra ước chung lớn nhất. Từ đó suy ra rằng số nguyên tố nào là ước của một tích thì cũng là ước của một thừa số, và như vậy chỉ có một cách phân tích. Chỗ tệ nhất là chính giữa một ô, sang phải nửa bước và lên cao nửa hàng. Bình phương khoảng cách ở đó là $\frac14+2\cdot\frac14=\frac34$, nhỏ hơn $1$. Với $\sqrt{-26}$, cũng chỗ ấy, bình phương khoảng cách là $\frac14+26\cdot\frac14=\frac{27}4$, xa quá mất rồi.

![Hình 5. Một ô của lưới √−2 và một ô của lưới √−26. Quanh mỗi mắt lưới là một hình tròn bán kính 1. Bên trái, các hình tròn phủ kín ô; bên phải, còn hở cả một khoảng lớn.](figs/05-vi.svg)

## Có khi chẳng cần số mới

Bác Hollakarr đứng xem nãy giờ, và bác muốn biết nếu thêm vào khối lập phương bảy khối thì sao: $y^2=x^3+7$. Lần này ta được $8,15,34,71,132$, chẳng số nào là bình phương. Ở đây chỉ cần số dư thông thường. Nếu $x$ chẵn thì $y^2$ chia cho $8$ dư $7$, nhưng bình phương chia cho $8$ chỉ dư $0$, $1$ hoặc $4$. Vậy $x$ lẻ. Bây giờ cộng $1$ vào cả hai vế, vì $x^3+8$ tách được thành hai thừa số:

$$y^2+1=(x+2)(x^2-2x+4)$$

| $x$ | $y^2+1$ sẽ phải là | Một số nguyên tố chia cho 4 dư 3 |
|---:|---|---|
| $3$ | $5\cdot7$ | $7$ |
| $5$ | $7\cdot19$ | $19$ |
| $7$ | $9\cdot39$ | $3$, lấy từ $39=3\cdot13$ |
| $9$ | $11\cdot67$ | $67$ |

Thừa số thứ hai là $(x-1)^2+3$, và vì $x$ lẻ nên nó chia cho $4$ dư $3$. Nếu mọi thừa số nguyên tố của nó đều dư $1$ thì tích cũng dư $1$. Vậy phải có một số nguyên tố dư $3$. Nhưng một số nguyên tố như thế không bao giờ là ước của số có dạng $y^2+1$. (Bình phương chia cho $7$ không bao giờ dư $6$, chia cho $11$ không bao giờ dư $10$, và với số nguyên tố nào thuộc loại này cũng vậy. Đó là một định lý cũ về các bình phương, ta đem ra dùng ở đây.) Cho nên phương trình không có nghiệm, bạn có tìm xa đến đâu cũng thế.

Nếu chỉ tính số dư khi chia cho một số nguyên tố thì cũng phương trình ấy lại có rất nhiều nghiệm. Chẳng hạn với $11$, ta có thể lấy $x=2$ và $y=2$, vì $4$ và $15$ cho cùng số dư.

## Những gì đã biết

Louis Mordell chứng minh rằng với mỗi $k$ khác $0$, phương trình $y^2=x^3+k$ chỉ có hữu hạn nghiệm nguyên. Vậy danh sách nghiệm bao giờ cũng có chỗ hết, nhưng chỉ riêng định lý thì không cho biết chỗ ấy ở đâu.

Còn một cặp cuối cùng. $8$ và $9$ là hai số liền nhau, và cả hai đều là lũy thừa, $2^3$ và $3^2$. Có cặp thứ hai như vậy không? Năm 1844, Eugène Catalan nói là không, nhưng ông không chứng minh được. Lời ấy cứ là lời đoán cho đến năm 2002, khi Preda Mihăilescu chứng minh được nó.

![Hình 6. Mọi bình phương, lập phương và lũy thừa cao hơn, đến 150. Hai số 8 và 9 đứng sát nhau, còn giữa 25 và 27 có một số xen vào.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ tổng sang tích, rồi từ tích đến một phương trình nhỏ xíu.](figs/07-vi.svg)

Đống khối gỗ được cất lại vào hộp. Mỗi tầng chín khối, và có một khối nằm chính giữa mà cả buổi tối không ai trông thấy.

::: {.verse}
**Số mới đến lớp**

| Số mới vào lớp học,
| Đứa nào cũng thật thà.
| Căn trừ hai giữ lời,
| Chỉ một cách tách ra.
|
| Căn trừ hai mươi sáu
| Cũng cúi đầu, khoanh tay,
| Mà số hai mươi bảy
| Lại có hai cách bày.
|
| Gặp số mới, hãy hỏi:
| "Tách được mấy kiểu nào?"
| Nghe bảo một, đừng vội,
| Hỏi thêm câu: "Vì sao?"
:::

Bác Hollakarr cài lại hai cây bút chì lên vành tai. Bác bảo, thùng nào trong nhà kho của bác cũng là khối lập phương cạnh một mét, và bác thích chồng chúng thành những khối lập phương lớn. Hai hình vuông cộng lại có thể thành một hình vuông, sợi dây mười hai nút nào mà chẳng biết. Vậy thì hai khối lập phương cộng lại hẳn cũng thành một khối lập phương được. Có đúng thế không?

## Bí mật toán học

> **Thêm hai khối.** Nghiệm nguyên duy nhất của $y^2+2=x^3$ là $x=3$ với $y=5$ hoặc $y=-5$.
>
> **Vì sao.** Các số $a+b\sqrt{-2}$ với $a,b$ nguyên có **chuẩn** $a^2+2b^2$, có phép chia với số dư, và do đó có **sự phân tích duy nhất ra thừa số nguyên tố**. Hai thừa số $y+\sqrt{-2}$ và $y-\sqrt{-2}$ không có ước chung nào ngoài $1$ và $-1$, nên mỗi thừa số là một số lập phương.
>
> **Thêm bảy khối.** Phương trình $y^2=x^3+7$ không có nghiệm nguyên.
>
> **Định lý Mordell.** Với mỗi số nguyên $k\neq0$, phương trình $y^2=x^3+k$ chỉ có hữu hạn nghiệm nguyên.
>
> **Giả thuyết Catalan, nay là định lý Mihăilescu.** Với các số nguyên $x,y\geq1$ và $p,q\geq2$, ta có $x^p-y^q=1$ khi và chỉ khi $x^p=3^2$ và $y^q=2^3$.

Cách đọc các ký hiệu: $\sqrt{-2}$ là một số có bình phương bằng $-2$, và $k\neq0$ nghĩa là $k$ khác $0$. "Phân tích duy nhất" nghĩa là mỗi số chỉ tách ra thừa số nguyên tố theo một cách, nếu ta không kể thứ tự và các thừa số $-1$. Hai định lý cuối không được chứng minh ở đây. Ta lấy chúng từ cuốn sách tra cứu.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tìm kiếm | Con mèo lạc giữa các khối lập phương | Tìm ra nghiệm, nhưng không chứng minh được là đã hết |
| $\sqrt{-2}$ | Người khách chỉ có một điều kiện | Đổi tổng thành tích |
| Chuẩn | Thước đo cho các số mới | Biết số nào có thể là ước của số nào |
| Lập phương trong giỏ | Số nguyên tố đi thành bộ ba | Hai thừa số không có gì chung thì mỗi số là lập phương |
| Phân tích duy nhất | $27$ theo hai cách với $\sqrt{-26}$ | Phải kiểm tra trước khi dùng |
| Hỏi số dư trước | $y^2=x^3+7$ | Có khi một phép thử nhỏ là đủ |

## Thử nghĩ xem

1. Oliver lấy $a=1$ và $b=3$. Số nào đứng trước $\sqrt{-2}$ trong $(1+3\sqrt{-2})^3$? Kết quả có thể là một số $y+\sqrt{-2}$ không?
2. Trong chứng minh với hai khối, ta dùng chuyện $y$ lẻ ở chỗ nào?
3. Có người thử mọi $x$ đến một triệu cho phương trình $y^2=x^3+6$ mà không thấy gì. Người ấy biết được điều gì, và chưa biết điều gì?

::: {.answers}
**Lời giải.** 1. $b(3a^2-2b^2)=3(3-18)=-45$. Không, vì đứng trước $\sqrt{-2}$ phải là đúng số $1$. 2. Ở chỗ ước chung. Chuẩn của nó là ước của $8$ và của $y^2+2$. Chỉ vì $y^2+2$ lẻ nên mới còn lại mỗi chuẩn $1$. 3. Người ấy biết rằng đến một triệu thì không có nghiệm. Về những số lớn hơn, cuộc tìm kiếm chẳng cho biết gì. Chỉ có định lý Mordell cho biết là không thể có vô số nghiệm.
:::

## Ghi chú lịch sử

**Lời thách đố không kèm chứng minh.** Vào thế kỷ mười bảy, Pierre de Fermat, một luật gia ở Toulouse, đưa ra hai bài toán thách các nhà toán học nước Anh: một bình phương cộng $2$ thành số lập phương, và một bình phương cộng $4$ thành số lập phương. Ông nói mình giải được cả hai bằng phép xuống thang vô hạn, nhưng không kể chi tiết. Còn con đường đi qua những số mới như $a+b\sqrt{-2}$ bắt nguồn từ một ý tưởng của Leonhard Euler. Vậy điều Oliver tình cờ gặp khi chơi khối gỗ sau bữa tối đã từng là lời thách đố giữa hai đất nước.

*Nguồn: K. Conrad, "Examples of Mordell's equation", Đại học Connecticut; MacTutor History of Mathematics, bài về định lý cuối cùng của Fermat, Đại học St Andrews.*

**Một lá thư khiêm tốn.** Lời đoán về $8$ và $9$ được in trong tạp chí của August Crelle năm 1844. Catalan nhờ chủ bút công bố giúp một định lý mà ông tin là đúng, dù "chưa chứng minh được trọn vẹn; có lẽ người khác sẽ may mắn hơn". Người khác đã may mắn hơn thật, nhưng phải mất hơn một thế kỷ rưỡi. Chứng minh của Mihăilescu ra mắt năm 2004, trong chính tạp chí ấy. Thế là lời đoán và lời chứng minh đứng cùng một dãy trên giá sách, cách nhau chừng năm trăm tập.

*Nguồn: MacTutor History of Mathematics, bài về Eugène Charles Catalan; P. Mihăilescu, "Primary cyclotomic units and a proof of Catalan's conjecture", Journal für die reine und angewandte Mathematik 572 (2004).*

**Thêm bảy, và một đồng tiền.** Bản tiêu chuẩn về chữ ký của Bitcoin mô tả các điểm của nó trong một dòng: chúng nằm trên đường cong có phương trình $y^2=x^3+7$ trên các số nguyên modulo $p$. Số nguyên tố $p$ ở đây là $2^{256}-2^{32}-977$. Với số nguyên thì đường cong này chẳng có điểm nào, như ta đã chứng minh cho bác Hollakarr xem. Với số dư thì nó có nhiều điểm đến mức không ai chép ra hết được.

*Nguồn: Bitcoin Improvement Proposal 340, "Schnorr Signatures for secp256k1"; Certicom Research, "SEC 2: Recommended Elliptic Curve Domain Parameters", bản 2.0, 2010.*
