---
title: Ai đọc ai?
form: 2
quote: "Đồng hồ khai đã đọc cú đẩy. Cú đẩy cũng khai y như vậy về đồng hồ. Đã trả tiền làm thêm giờ cho cả hai."
by: "Phiếu lương của Xưởng Tối"
---

Cuốn sổ của bác ghi số nặng như một viên đá lát đường, và nó mới rơi từ trên thang xuống đúng một lần. Đó là tối thứ ba kể từ hôm Oliver đẩy thử cỗ máy. Nó lộn hai vòng giữa không trung rồi hạ cánh phẳng lì lên chiếc bánh mì kẹp của Oliver.

Oliver gỡ sổ ra và chùi bơ trên trang giấy. Một góc sổ còn dính bánh nên cậu phải cầm nó nằm ngang, thành thử cậu cũng đọc trang giấy theo chiều ngang. "Trong này ghi là có một cú đẩy đi dọc bức tường để xem các đồng hồ," cậu nói.

"Đồng hồ xem cú đẩy chứ," bác ghi số nói vọng xuống. Bác làm nghề này đã ba mươi năm.

Nhưng sổ ghi đúng như thế thật, và mọi con số đều nằm đúng chỗ. Vậy thì ai đã đọc ai?

## Trang sổ nằm ngang

Đây là trang sổ do bác ghi số viết. Mỗi hàng thuộc về một đồng hồ, mỗi cột là một cú đẩy ai đó đã thử trong ngày.

| Đồng hồ | $(1;\ 1)$ | $(3;\ 1)$ | $(2;\ -1)$ |
|---|---:|---:|---:|
| $x+2y$ | 3 | 5 | 0 |
| $x-y$ | 0 | 2 | 3 |
| $x$ | 1 | 3 | 2 |

Đọc theo hàng thì một đồng hồ đứng yên, còn các cú đẩy lần lượt đi qua. Đó là việc của đồng hồ. Bây giờ bạn thử đọc theo cột, chẳng hạn cột ở giữa. Ở đó cú đẩy $(3;\ 1)$ đứng yên, còn các đồng hồ lần lượt đi qua: 5, 2, 3. Mỗi đồng hồ ứng với một con số.

![Hình 1. Vẫn chín con số ấy. Bên trái, mỗi hàng thuộc về một đồng hồ. Bên phải, hàng đổi chỗ cho cột và mỗi hàng thuộc về một cú đẩy.](figs/01-vi.svg)

Hãy tưởng tượng một viên thanh tra đi dọc bức tường, trong túi có đúng một cú đẩy. Đến đồng hồ nào ông cũng đẩy cú ấy, ghi lại con số, rồi đi tiếp. Khi đó chính *ông* là một dụng cụ: đưa vào một đồng hồ, ông cho ra một con số. Viên thanh tra mang cú đẩy $v$ được gọi là **phép lấy giá trị** tại $v$, và người ta viết

$$\operatorname{ev}_v(\varphi)=\varphi(v)$$

Hai vế là cùng một con số. Chỉ có dụng cụ và vật được đo là đổi chỗ cho nhau.

Viên thanh tra có công bằng với phép cộng không? Trong câu chuyện đầu tiên, hai đồng hồ được nối chung vào một mặt số. Từ $x+2y$ và $x-y$, ta được $2x+y$. Với cú đẩy $(3;\ 1)$ của mình, viên thanh tra đọc ở đó được $6+1=7$, và đúng là $5+2$. Không thể khác được, vì mặt số nối chung vốn làm ra để chỉ tổng. Cũng thế, ở chiếc đồng hồ có bánh răng tăng gấp ba, ông đọc được con số gấp ba. Vậy viên thanh tra cũng là một phiếm hàm tuyến tính. Chỉ khác là ông làm việc trên không gian các đồng hồ, còn đồng hồ thì làm việc trên không gian các cú đẩy.

Các phiếm hàm trên $V$ tạo thành không gian đối ngẫu $V^{*}$. Đây cũng là một không gian vector như mọi không gian khác, nên lại có không gian đối ngẫu của nó. Người ta gọi đó là **không gian đối ngẫu thứ hai** và viết là $V^{**}$. Mỗi viên thanh tra là một phần tử của không gian ấy.

Ta vẽ được viên thanh tra đúng theo cách đã vẽ đồng hồ. Chỉ cần một mặt phẳng trong đó mỗi *điểm* là một đồng hồ: đồng hồ $ax+by$ đứng ở điểm $(a;\ b)$. Ở đó, viên thanh tra mang cú đẩy $(3;\ 1)$ đọc được $3a+b$. Vậy ông là một chồng đường thẳng song song, và lần này nằm trên các đường là những chiếc đồng hồ.

![Hình 2. Trong mặt phẳng này mỗi điểm là một đồng hồ. Cú đẩy (3; 1) đã thành một chồng đường thẳng: đồng hồ x + 2y nằm trên đường 5, đồng hồ x − y trên đường 2 và đồng hồ x trên đường 3.](figs/02-vi.svg)

::: {.verse}
**Soi gương**

| Đồng hồ khoe: "Tớ đo cậu đây!"
| Cú đẩy: "Không, tớ đo cậu này!"
| Hai bên giở sổ ra so thử,
| Bên nào cũng số hai trong tay.
:::

## Viên thanh tra có khi nào mất cú đẩy không?

Hai cú đẩy khác nhau cho hai viên thanh tra khác nhau. Với cỗ máy của ta, điều này thấy ngay. Nếu ở đồng hồ nào hai cú đẩy cũng cho cùng một số, thì ở đồng hồ $x$ và đồng hồ $y$ cũng vậy, mà hai chiếc này chỉ thẳng vị trí của hai tay gạt. Trong một không gian bất kỳ, ta lập luận như sau. Cho $u$ và $v$ khác nhau. Khi ấy $u-v$ không phải vector 0, nên có thể lấy nó làm vector đầu tiên của một cơ sở. Đồng hồ đầu tiên của cơ sở đối ngẫu chỉ 1 với nó. Chiếc đồng hồ này phân biệt được $u$ và $v$, vì hai số chỉ của nó chênh nhau 1.

Câu hỏi kia khó hơn. Liệu có viên thanh tra nào chẳng mang cú đẩy nào mà vẫn trả lời công bằng không? Giả sử có một người lạ đi dọc bức tường. Ta được hỏi ông ta về từng đồng hồ, nhưng không được nhìn vào túi. Ta hỏi về $x$, ông ta đáp 5. Ta hỏi về $y$, ông ta đáp 1. Thế là ta biết hết phần còn lại, vì ông ta công bằng: về $ax+by$, ông ta buộc phải nói $5a+b$. Nhưng cú đẩy $(5;\ 1)$ cũng nói đúng như thế. Vậy trong túi ông ta chính là cú ấy.

Trong mọi không gian hữu hạn chiều, chuyện đều diễn ra như vậy. Ở đó $V$ và $V^{*}$ có cùng số chiều, $V^{*}$ và $V^{**}$ cũng thế. Các viên thanh tra không cần nhiều chỗ hơn các cú đẩy, cú đẩy khác nhau thì cho thanh tra khác nhau, nên không còn dư viên thanh tra nào. Trong túi viên nào cũng có một cú đẩy.

## Hai nhân viên văn phòng

Oliver khoái chí và đi luôn một bước nữa. "Đồng hồ có cùng số chiều với cú đẩy," cậu nói, "vậy đồng hồ cũng chỉ là cú đẩy mà thôi."

Câu ấy cậu đã nói một lần rồi, hôm cầm viên phấn. Lần này giáo sư bảo cậu sang văn phòng, nơi có hai nhân viên ngồi quay lưng vào nhau. Người thứ nhất có một danh sách thanh nối, người thứ hai có một danh sách khác. Cả hai nhận chung một việc: "Xin viết ra chiếc đồng hồ ứng với cú đẩy $(1;\ 0)$."

Người thứ nhất dùng hai thanh đơn giản $(1;\ 0)$ và $(0;\ 1)$. Cơ sở đối ngẫu của chúng là $x$ và $y$. Cú đẩy đã cho là thanh thứ nhất của anh, nên anh viết đồng hồ thứ nhất: $x$.

Người thứ hai dùng hai thanh $b_1=(2;\ 1)$ và $b_2=(1;\ 1)$ với hai đồng hồ $\varphi_1=x-y$ và $\varphi_2=-x+2y$. Với anh, cú đẩy ấy là $b_1-b_2$. Thế là anh viết $\varphi_1-\varphi_2=(x-y)-(-x+2y)=2x-3y$.

![Hình 3. Hai nhân viên, một cú đẩy, hai câu trả lời. Không ai làm sai bước nào.](figs/03-vi.svg)

Hai người so giấy với nhau và tái mặt. Họ hỏi đâu mới là câu trả lời đúng. Nhưng chẳng có câu nào là câu đúng cả. Mỗi cơ sở cho một phép ghép giữa $V$ và $V^{*}$, ghép đủ cả và không lẫn vào nhau, nhưng cơ sở khác thì có thể ra phép ghép khác. Chừng nào chưa nói rõ dùng cơ sở nào, chừng ấy không ai bảo được đồng hồ nào ứng với cú đẩy nào. Cùng số chiều thôi thì chưa đủ.

Giáo sư bèn giao việc thứ hai: "Xin viết ra viên thanh tra ứng với cú đẩy $(1;\ 0)$." Hai người viết cùng một dòng: với đồng hồ $ax+by$, ông ta nói $a$. Bởi viên thanh tra sinh ra từ một quy tắc, "đọc số chỉ tại cú đẩy này", và quy tắc ấy không nhắc đến thanh nối nào. Ai làm theo cũng gặp cùng một viên thanh tra. Vì vậy người ta không cần phân biệt cú đẩy với viên thanh tra mang nó, và viết luôn $V^{**}=V$.

| Từ | Đến | Cùng số chiều? | Phép ghép có cần cơ sở không? |
|---|---|---|---|
| cú đẩy $V$ | đồng hồ $V^{*}$ | có | có, và cơ sở khác có thể cho phép ghép khác |
| cú đẩy $V$ | thanh tra $V^{**}$ | có | không, quy tắc là $\operatorname{ev}_v(\varphi)=\varphi(v)$ |

Các nhà toán học gọi phép ghép loại thứ hai là phép ghép **tự nhiên**: quy tắc của nó không đòi ai phải chọn gì.

![Hình 4. Đường từ V sang không gian đối ngẫu cần một cơ sở, đường tiếp theo cũng vậy. Con đường phía dưới đi thẳng tới không gian đối ngẫu thứ hai mà không cần cơ sở.](figs/04-vi.svg)

Hai con đường trong Hình 4 có dẫn tới cùng một viên thanh tra không? Còn tùy cơ sở. Người thứ nhất đưa $(1;\ 0)$ sang đồng hồ $x$. Nếu anh vẫn dùng cơ sở $x$, $y$ thì bước sau dẫn tới viên thanh tra nói 1 về $x$ và nói 0 về $y$. Đó là viên mang cú đẩy $(1;\ 0)$, và đường phía dưới cũng dẫn tới đấy. Nhưng giả sử người thứ hai làm bước sau, với cơ sở $\varphi_1$, $\varphi_2$. Với anh này, $x$ là $2\varphi_1+\varphi_2$, nên anh tới viên thanh tra nói 2 về $\varphi_1$ và nói 1 về $\varphi_2$. Trong túi viên ấy lại là cú đẩy $2b_1+b_2=(5;\ 3)$.

## Phim và khán giả

Nhiều chương trình gợi ý phim dựa trên chính một bảng đọc được hai chiều như thế. Ta tả một bộ phim bằng hai con số, chẳng hạn 3 màn hài hay và 1 cảnh rượt đuổi. Ta cũng tả một khán giả bằng hai con số: anh ta cho 2 điểm mỗi màn hài và 1 điểm mỗi cảnh rượt đuổi. Vậy phim này được anh ta chấm $2\cdot3+1\cdot1=7$ điểm.

Với rạp chiếu phim, khán giả là những đồng hồ, còn phim lần lượt đi qua. Với nhà làm phim, bộ phim là viên thanh tra, lần lượt đến gặp từng khán giả để xem ai sẽ thích. Chương trình gợi ý phim có thể làm việc với những danh sách như thế, nhưng dài hơn nhiều. Nó đoán các con số từ những lần chấm điểm cũ.

## Viên thanh tra túi rỗng

Trên chiếc kệ vô tận, câu chuyện kết thúc khác. Bây giờ $V$ là không gian của mọi đa thức. Lần trước ta đã gặp các đồng hồ hệ số, mỗi lũy thừa một chiếc, và đồng hồ $\sigma$ chỉ tổng của mọi hệ số. Không tổ hợp nào của những chiếc kia làm ra được $\sigma$. Vậy các đồng hồ hệ số cùng với $\sigma$ độc lập tuyến tính, và chúng là một phần của một cơ sở của $V^{*}$. Bước cuối này ta tạm tin mà không chứng minh. Đó là lời hứa ở Chương 1: mọi họ độc lập đều mở rộng được thành cơ sở.

Trên một cơ sở như thế, ta được tùy ý đặt câu trả lời cho một viên thanh tra. Cho viên thanh tra $\theta$ (đọc là "tê-ta") nói 0 với mỗi đồng hồ hệ số, nói 1 với $\sigma$ và nói 0 với mọi chiếc còn lại của cơ sở đã chọn. Trong túi ông có đa thức nào? Mọi hệ số của nó phải bằng 0, vì ông nói thế. Vậy đó là đa thức 0. Nhưng khi ấy tổng các hệ số cũng bằng 0, mà ông lại nói 1.

![Hình 5. Viên thanh tra nói 0 với từng hệ số và nói 1 với tổng của chúng. Không đa thức nào làm được như vậy.](figs/05-vi.svg)

Vậy là túi ông rỗng. Trên chiếc kệ vô tận, vector vẫn là thanh tra, và vector khác nhau vẫn là thanh tra khác nhau, nhưng có những thanh tra không ứng với vector nào. Không gian vô hạn chiều nào cũng có một viên như thế, và cách tìm vẫn vậy: lấy một cơ sở, các đồng hồ tọa độ của nó, và dùng làm $\sigma$ chiếc đồng hồ cho số 1 với mọi phần tử của cơ sở. Lần nào ta cũng phải dựa vào lời hứa về các cơ sở. Lời hứa ấy bảo rằng có $\theta$, nhưng không cho ta biết ông trả lời thế nào về mọi đồng hồ.

## Con đường đã đi

![Hình 6. Từ cuốn sổ nằm ngang đến viên thanh tra túi rỗng.](figs/06-vi.svg)

Giáo sư mua đền Oliver một chiếc bánh mì kẹp mới. Bác ghi số nhận lại sổ, nhìn trang giấy nằm ngang một hồi lâu, rồi vẽ vào hai lề mỗi bên một mũi tên nhỏ.

::: {.verse}
**Làm thêm giờ**

| Hàng ngang đọc hết một lần,
| Cột rồi cũng đọc, chẳng cần hơn nhau.
| Chín con số, trước như sau,
| Tiền công chia đúng hai đầu, thế thôi.
:::

Trong sổ có một trang gần như toàn số 0. Oliver định xé nó đi, vì nó chẳng nói gì. "Để yên đấy," bác ghi số bảo. "Trang ấy tả một nơi bác chưa từng đặt chân đến." Những chiếc đồng hồ chẳng chỉ gì cả thì cho ta biết được điều gì?

## Bí mật toán học

> **Không gian đối ngẫu thứ hai.** Cho $V$ là không gian vector trên trường $F$. Không gian đối ngẫu thứ hai của nó là $V^{**}=(V^{*})^{*}$, không gian của các phiếm hàm tuyến tính trên $V^{*}$.
>
> **Phép lấy giá trị.** Với $v$ thuộc $V$, ánh xạ $\operatorname{ev}_v:V^{*}\to F$, $\operatorname{ev}_v(\varphi)=\varphi(v)$, là tuyến tính, nên nó thuộc $V^{**}$. Ánh xạ $E:V\to V^{**}$, $E(v)=\operatorname{ev}_v$, cũng tuyến tính.
>
> **Đơn ánh.** Với mọi $V$, ánh xạ $E$ là đơn ánh: với mỗi $v\neq0$ có một $\varphi$ thuộc $V^{*}$ sao cho $\varphi(v)\neq0$.
>
> **Hữu hạn chiều.** Nếu $V$ hữu hạn chiều thì $E$ là một đẳng cấu. Nó được định nghĩa mà không cần cơ sở, và người ta viết $V^{**}=V$.
>
> **Vô hạn chiều.** Nếu $V$ vô hạn chiều thì $E$ không phải toàn ánh. (Chứng minh dùng đến điều này: mọi họ độc lập tuyến tính đều mở rộng được thành cơ sở.)

Hai ngôi sao trong $V^{**}$ có nghĩa là: lấy không gian đối ngẫu, rồi lại lấy không gian đối ngẫu của không gian vừa có. $\operatorname{ev}_v(\varphi)$ đọc là "phép lấy giá trị tại $v$, áp dụng cho phi". Đơn ánh nghĩa là hai phần tử khác nhau có ảnh khác nhau, còn toàn ánh nghĩa là phần tử nào của đích cũng là ảnh của một phần tử nào đó.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phép lấy giá trị tại $v$ | Thanh tra có một cú đẩy trong túi | Biến một vector thành một phiếm hàm |
| Không gian đối ngẫu thứ hai | Cuốn sổ nằm ngang | Đổi vai đồng hồ và cú đẩy |
| Đơn ánh | Thế nào cũng có đồng hồ thấy chỗ khác | Kiểm tra hai vector có bằng nhau không |
| $V^{**}=V$ | Túi không bao giờ rỗng | Đọc lại một định lý khi đổi vai $V$ và $V^{*}$ |
| $V$ và $V^{*}$ | Hai nhân viên, hai câu trả lời | Không ghép chúng khi chưa nói rõ cơ sở |
| Kệ vô tận | Viên thanh tra túi rỗng | Biết dấu bằng ấy hết đúng ở đâu |

## Thử nghĩ xem

1. Viên thanh tra mang cú đẩy $(1;\ 2)$ đến chỗ đồng hồ $3x-y$. Ông ghi số mấy? Hãy kể một đồng hồ khác mà ông cũng ghi đúng số ấy.
2. Một người lạ nói 4 về đồng hồ $x+y$ và nói 2 về đồng hồ $x-y$. Trong túi người ấy là cú đẩy nào?
3. Một nhân viên thứ ba dùng hai thanh $(1;\ 0)$ và $(0;\ -1)$. Anh viết đồng hồ nào cho $(1;\ 0)$, và đồng hồ nào cho $(0;\ 1)$? Anh cho cùng kết quả với ai trong hai người kia?

::: {.answers}
**Lời giải.** 1. Ông ghi $3\cdot1-2=1$. Đồng hồ $x$ cũng cho ông số 1, và mọi đồng hồ $ax+by$ có $a+2b=1$ đều vậy. 2. Tổng hai đồng hồ là $2x$, nên $2x=6$ và $x=3$. Hiệu của chúng là $2y=2$, nên $y=1$. Trong túi là $(3;\ 1)$. 3. Cơ sở đối ngẫu của anh là $x$ và $-y$. Với $(1;\ 0)$ anh viết $x$. Cú đẩy $(0;\ 1)$ bằng $-1$ lần thanh thứ hai của anh, nên anh viết $-1\cdot(-y)=y$. Anh khớp với người thứ nhất ở mọi cú đẩy, dù dùng thanh khác. Vậy hai cơ sở khác nhau có thể cho cùng một phép ghép, nhưng không bắt buộc phải thế.
:::

## Ghi chú lịch sử

**Vị giáo sư trong giới buôn đồ cổ.** Người ta nhận ra những phép dựng không phụ thuộc vào cách chọn từ lâu trước khi có từ để gọi chúng. Năm 1942, Samuel Eilenberg và Saunders Mac Lane cho cụm từ "đẳng cấu tự nhiên" một nghĩa rõ ràng, và năm 1945 họ công bố lý thuyết tổng quát về các phạm trù. MacTutor kể rằng Eilenberg còn một cuộc đời thứ hai: ông sưu tầm và buôn bán tác phẩm nghệ thuật Nam Á và Đông Nam Á, và giới ấy gọi ông là "Giáo sư". Năm 1987 ông tặng một phần lớn bộ sưu tập cho Bảo tàng Metropolitan ở New York. Đáp lại, bảo tàng góp tiền lập một ghế giáo sư thỉnh giảng về toán ở Đại học Columbia.

*Nguồn: MacTutor History of Mathematics Archive, "Samuel Eilenberg".*
